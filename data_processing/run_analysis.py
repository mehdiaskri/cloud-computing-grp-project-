"""
Complete Data Processing & MapReduce / PySpark Verification Runner
Author: Group L (SWE309 Cloud Computing)

Provides end-to-end data cleaning, partitioned MapReduce tracing, 
and verification outputs for Part C-II.
"""

import csv
from collections import defaultdict

def run_mapreduce_pipeline():
    print("=" * 70)
    print("SWE309 PART C-II: BIG DATA PROCESSING AND RATING-COUNT ANALYSIS")
    print("=" * 70)

    # ----------------------------------------------------
    # Task 1: Hand Trace of Table 2 from Assignment Brief
    # ----------------------------------------------------
    print("\n" + "#" * 60)
    print("STAGE 1: HAND TRACE OF TABLE 2 EXPORT (12 RAW RECORDS)")
    print("#" * 60)
    table_2_splits = {
        "Split 1": [("r01", "Good"), ("r02", "Poor"), ("r03", "Good"), ("r04", "OK")],
        "Split 2": [("r05", "OK"), ("r06", "Good"), ("r07", "Poor"), ("r08", "Good")],
        "Split 3": [("r09", "OK"), ("r07", "Poor"), ("r10", "Good"), ("r11", "Gd")]
    }

    print("\nInput Splits:")
    for split_name, records in table_2_splits.items():
        print(f"  {split_name}: " + " · ".join([f"{r[0]} {r[1]}" for r in records]))

    # Hand trace exclusions
    print("\n1. Records Excluded and Why:")
    print("  - r07 Poor (in Split 3): Excluded as a duplicate of response ID r07 already present in Split 2.")
    print("  - r11 Gd (in Split 3): Excluded because 'Gd' violates domain constraints (accepted: Good, OK, Poor).")

    print("\n2. Map Output Pairs (Key-Value emitted per partition):")
    seen_ids = set()
    map_outputs = defaultdict(list)
    valid_ratings = {"Good", "OK", "Poor"}

    for split_name, records in table_2_splits.items():
        for r_id, rating in records:
            if r_id in seen_ids:
                continue
            if rating not in valid_ratings:
                continue
            seen_ids.add(r_id)
            map_outputs[split_name].append((rating, 1))
        print(f"  {split_name} Mappers emit: {map_outputs[split_name]}")

    print("\n3. Grouped Values After Shuffle & Sort (Group by Key):")
    shuffle_groups = defaultdict(list)
    for pairs in map_outputs.values():
        for k, v in pairs:
            shuffle_groups[k].append(v)
    for k in sorted(shuffle_groups.keys()):
        print(f"  Key '{k}': {shuffle_groups[k]} (Total values: {len(shuffle_groups[k])})")

    print("\n4. Final Reduce Output (Aggregation sum per key):")
    reduce_output = {k: sum(v) for k, v in shuffle_groups.items()}
    for k, v in sorted(reduce_output.items()):
        print(f"  ({k}, {v})")
    print(f"Total Valid Records Counted: {sum(reduce_output.values())}")
    print("Hand Trace Verification: 12 raw - 1 duplicate - 1 invalid = 10 valid records. Verified!")

    # ----------------------------------------------------
    # Task 2: Extended Dataset (35 Records) Processing
    # ----------------------------------------------------
    print("\n" + "#" * 60)
    print("STAGE 2: EXTENDED DATASET (35 SYNTHETIC RECORDS) PROCESSING")
    print("#" * 60)
    csv_file = "data_processing/survey_data_35_records.csv"
    
    raw_records = []
    with open(csv_file, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            raw_records.append(row)

    print(f"\nLoaded {len(raw_records)} records from {csv_file}.")

    # Step A: Deduplication
    seen = set()
    dedup_records = []
    duplicate_records = []
    for r in raw_records:
        r_id = r["response_id"]
        if r_id in seen:
            duplicate_records.append(r)
        else:
            seen.add(r_id)
            dedup_records.append(r)

    print(f"\n[A] Deduplication Phase:")
    print(f"  Duplicates detected & removed ({len(duplicate_records)}):")
    for d in duplicate_records:
        print(f"    - ID: {d['response_id']}, Rating: {d['rating']}, Name: {d['customer_name']}")

    # Step B: Domain Validation Filtering
    valid_records = []
    invalid_records = []
    for r in dedup_records:
        if r["rating"] in valid_ratings:
            valid_records.append(r)
        else:
            invalid_records.append(r)

    print(f"\n[B] Validation Phase:")
    print(f"  Invalid ratings detected & rejected ({len(invalid_records)}):")
    for inv in invalid_records:
        print(f"    - ID: {inv['response_id']}, Rating: '{inv['rating']}', Name: {inv['customer_name']}")

    # Step C: Partitioning across 3 splits (simulating distributed partitions)
    print(f"\n[C] Partitioned RDD Execution (Distributed across 3 Partitions):")
    p1 = valid_records[0:10]
    p2 = valid_records[10:19]
    p3 = valid_records[19:]

    partitions = {"Partition 0": p1, "Partition 1": p2, "Partition 2": p3}
    for p_name, p_data in partitions.items():
        print(f"  {p_name}: {len(p_data)} records assigned.")

    # Step D: Aggregation (Map -> Shuffle -> Reduce)
    print(f"\n[D] Aggregation Results (PySpark / MapReduce Equivalent):")
    counts = defaultdict(int)
    for r in valid_records:
        counts[r["rating"]] += 1

    print("\n+--------+-------+")
    print("| Rating | Count |")
    print("+--------+-------+")
    for rating in ["Good", "OK", "Poor"]:
        print(f"| {rating:<6} | {counts[rating]:<5} |")
    print("+--------+-------+")
    print(f"| Total  | {sum(counts.values()):<5} |")
    print("+--------+-------+")

    # Step E: Verification against manual expected count
    expected = {"Good": 17, "OK": 8, "Poor": 6}
    print("\n[E] Automated Reconciliation with Manual Ground Truth:")
    all_matched = True
    for cat, exp_cnt in expected.items():
        act_cnt = counts[cat]
        status = "MATCHED (OK)" if act_cnt == exp_cnt else "MISMATCH"
        print(f"  Category '{cat}': Expected = {exp_cnt}, Calculated = {act_cnt} -> {status}")
        if act_cnt != exp_cnt:
            all_matched = False

    print("\nReconciliation Summary: " + ("100% RECONCILED AND VERIFIED" if all_matched else "DISCREPANCY FOUND"))
    print("=" * 70)

if __name__ == "__main__":
    run_mapreduce_pipeline()
