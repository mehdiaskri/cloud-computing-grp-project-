"""
PySpark Batch Processing Job for Company A Survey Service (Part C-II)
Author: Group L (SWE309 Cloud Computing)

This script:
1. Loads the extended survey dataset (>= 30 records).
2. Cleans the data:
   - Excludes duplicates based on response_id (maintaining idempotent processing).
   - Excludes invalid ratings not in {'Good', 'OK', 'Poor'}.
3. Distributes computation across 3 partitions (mirroring the 3 input splits).
4. Performs MapReduce-style aggregation (map to (rating, 1) and reduceByKey / groupBy).
5. Outputs the final counts and verifies against the manual count.
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count

def run_spark_job():
    print("=" * 65)
    print("PYSPARK LOCAL-MODE DATA PROCESSING PIPELINE")
    print("=" * 65)

    # Initialize Spark Session in local mode
    spark = SparkSession.builder \
        .appName("CompanyA_SurveyRatingCount") \
        .master("local[2]") \
        .getOrCreate()
    
    # Silence excessive Spark logs for clean output
    spark.sparkContext.setLogLevel("WARN")

    csv_path = "data_processing/survey_data_35_records.csv"
    print(f"\n[STEP 1] Loading raw survey dataset from: {csv_path}")
    raw_df = spark.read.csv(csv_path, header=True, inferSchema=True)
    total_raw = raw_df.count()
    print(f"Total raw records loaded: {total_raw}")
    raw_df.show(10, truncate=False)

    # Deduplication based on response_id
    print("\n[STEP 2] Deduplicating records by 'response_id'...")
    dedup_df = raw_df.dropDuplicates(["response_id"])
    total_after_dedup = dedup_df.count()
    duplicates_removed = total_raw - total_after_dedup
    print(f"Duplicates removed: {duplicates_removed} (Remaining: {total_after_dedup})")

    # Domain Filtering: Allowed ratings strictly {"Good", "OK", "Poor"}
    print("\n[STEP 3] Filtering out invalid ratings (not in {'Good', 'OK', 'Poor'})...")
    valid_ratings = ["Good", "OK", "Poor"]
    clean_df = dedup_df.filter(col("rating").isin(valid_ratings))
    total_valid = clean_df.count()
    invalid_removed = total_after_dedup - total_valid
    print(f"Invalid ratings removed: {invalid_removed} (Final valid records: {total_valid})")

    # Repartition into 3 partitions (simulating the 3 splits of MapReduce)
    partitioned_df = clean_df.repartition(3)
    print(f"\n[STEP 4] Partitioning RDD/DataFrame across {partitioned_df.rdd.getNumPartitions()} partitions.")

    # Aggregation: Group By Rating and Count (Map -> Shuffle -> Reduce)
    print("\n[STEP 5] Executing Aggregation (Map -> Shuffle -> Reduce):")
    rating_counts = partitioned_df.groupBy("rating").agg(count("*").alias("count")).orderBy(col("count").desc())
    rating_counts.show()

    # Convert to dictionary for verification
    result_dict = {row["rating"]: row["count"] for row in rating_counts.collect()}
    print("\n[STEP 6] Verification Against Expected Manual Counts:")
    expected_counts = {"Good": 17, "OK": 8, "Poor": 6}
    
    match = True
    for rating, exp_val in expected_counts.items():
        actual_val = result_dict.get(rating, 0)
        status = "PASSED" if actual_val == exp_val else "FAILED"
        print(f" - Rating '{rating}': Expected = {exp_val}, Actual = {actual_val} [{status}]")
        if actual_val != exp_val:
            match = False
            
    print(f"\nFinal Validation Status: {'ALL VERIFICATIONS PASSED (100% MATCH)' if match else 'VERIFICATION FAILED'}")
    spark.stop()

if __name__ == "__main__":
    run_spark_job()
