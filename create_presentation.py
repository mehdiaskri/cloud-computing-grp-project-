import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Theme colors
    NAVY = RGBColor(26, 54, 93)       # #1A365D
    SLATE = RGBColor(74, 85, 104)     # #4A5568
    TEAL = RGBColor(49, 151, 149)     # #319795
    DARK_BLUE = RGBColor(43, 108, 176) # #2B6CB0
    WHITE = RGBColor(255, 255, 255)

    def add_header(slide, title_text, category="SWE309 CLOUD COMPUTING — GROUP L"):
        # Header box
        header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.7), Inches(1.1))
        tf = header_box.text_frame
        tf.word_wrap = True
        
        p_cat = tf.paragraphs[0]
        p_cat.text = category.upper()
        p_cat.font.size = Pt(11)
        p_cat.font.bold = True
        p_cat.font.color.rgb = DARK_BLUE

        p_title = tf.add_paragraph()
        p_title.text = title_text
        p_title.font.size = Pt(22)
        p_title.font.bold = True
        p_title.font.color.rgb = NAVY

    # -------------------------------------------------------------
    # Slide 1: Title Slide
    # -------------------------------------------------------------
    blank_layout = prs.slide_layouts[6]
    s1 = prs.slides.add_slide(blank_layout)

    # Background accent
    bg_box = s1.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.3), Inches(4.5))
    tf1 = bg_box.text_frame
    tf1.word_wrap = True

    p0 = tf1.paragraphs[0]
    p0.text = "SWE309: CLOUD COMPUTING"
    p0.font.size = Pt(16)
    p0.font.bold = True
    p0.font.color.rgb = DARK_BLUE

    p1 = tf1.add_paragraph()
    p1.text = "Cloud Architecture Design & Distributed Data Processing\nfor Company A Survey Service"
    p1.font.size = Pt(32)
    p1.font.bold = True
    p1.font.color.rgb = NAVY

    p2 = tf1.add_paragraph()
    p2.text = "\nGroup L | Xiamen University Malaysia (XMUM)"
    p2.font.size = Pt(16)
    p2.font.color.rgb = SLATE

    p3 = tf1.add_paragraph()
    p3.text = "Members: MEHDI ASKRI (DSC2409068) | MOHAMED AMINE ELLOUZI (DSC2409073)\nFLISS MOHAMED AZIZ (SWE2402230) | DHOUAIBI MAHDI Mahdouch (SWE2404523) | Sami Mahmuda (CYS2409066)"
    p3.font.size = Pt(13)
    p3.font.bold = True
    p3.font.color.rgb = DARK_BLUE

    # -------------------------------------------------------------
    # Slide 2: Problem Context & Workload Assumptions
    # -------------------------------------------------------------
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Company A: Background, Context & Workload Profile")
    tb2 = s2.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.7), Inches(5.0))
    tf2 = tb2.text_frame
    tf2.word_wrap = True

    bullets2 = [
        ("Organisation & Scale: ", "Company A Sdn. Bhd. based in Kuala Lumpur; 120 total staff with a lean IT team of 3."),
        ("Workload Profile: ", "Average 500 survey responses/day (~1 KB/submission). Extreme campaign peaks reach 50 requests/sec for 10 minutes."),
        ("Operational Constraints: ", "Survey must operate 24/7 with zero server administration burden on the 3-person IT staff."),
        ("Data & Reporting: ", "Daily rating aggregation for management, on-demand single ID lookups for support desk, and 3-year data retention under Malaysia's PDPA."),
        ("Key Architectural Challenge: ", "Balancing high availability and rapid elasticity without incurring excessive idle virtual machine infrastructure costs.")
    ]
    for b_title, b_desc in bullets2:
        p = tf2.add_paragraph()
        p.space_after = Pt(14)
        run1 = p.add_run()
        run1.text = b_title
        run1.font.bold = True
        run1.font.size = Pt(15)
        run1.font.color.rgb = NAVY
        run2 = p.add_run()
        run2.text = b_desc
        run2.font.size = Pt(15)
        run2.font.color.rgb = SLATE

    # -------------------------------------------------------------
    # Slide 3: Theoretical Framework (Part A)
    # -------------------------------------------------------------
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Theoretical Foundations: NIST Characteristics & Cloud Models")
    tb3 = s3.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.7), Inches(5.0))
    tf3 = tb3.text_frame
    tf3.word_wrap = True

    bullets3 = [
        ("5 NIST Characteristics Applied: ", "On-demand self-service (API container deploy), Broad network access (HTTPS/TLS 1.3 across SE Asia), Resource pooling (multi-tenant compute/storage), Rapid elasticity (burst 0->50 rps), Measured service (per-second billing)."),
        ("Key Distinction: ", "Scalability (structural capacity to grow) vs. Elasticity (dynamic real-time resource adjustment matching demand) vs. Resilience (graceful failure recovery via health probes)."),
        ("Local Clusters vs. Cloud: ", "On-premise clusters/grids lack rapid elasticity (cannot scale to zero or surge beyond hardware), lack on-demand self-service, and lack pay-per-use metering."),
        ("Everyday Case (XMUM XMDrive): ", "Classified as SaaS under Private/Community deployment. Broad access & self-service shown clearly; rapid elasticity and measured service only partly shown due to fixed 5 GB quota and static physical SAN capacity.")
    ]
    for b_title, b_desc in bullets3:
        p = tf3.add_paragraph()
        p.space_after = Pt(12)
        run1 = p.add_run()
        run1.text = b_title
        run1.font.bold = True
        run1.font.size = Pt(14)
        run1.font.color.rgb = NAVY
        run2 = p.add_run()
        run2.text = b_desc
        run2.font.size = Pt(14)
        run2.font.color.rgb = SLATE

    # -------------------------------------------------------------
    # Slide 4: Foundational Lineage (GFS, MapReduce, Bigtable)
    # -------------------------------------------------------------
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Evolution of Distributed Systems: 2003-2006 to Modern Cloud")
    tb4 = s4.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.7), Inches(5.0))
    tf4 = tb4.text_frame
    tf4.word_wrap = True

    bullets4 = [
        ("Google File System (GFS, 2003) -> Colossus & Cloud Object Storage (GCS / S3): ", "GFS pioneered 64 MB chunks, single master, and 3x replication. Modern successors eliminate single-master bottlenecks via distributed metadata and replace 3x replication with Reed-Solomon erasure coding, exposing RESTful APIs."),
        ("MapReduce (2004) -> Apache Spark & Apache Beam / Dataflow: ", "Pioneered functional map/reduce abstractions with task re-execution. Modern successors eliminate multi-stage disk I/O bottlenecks by caching intermediate data in memory (Spark RDDs/DAGs) and unifying batch and streaming pipelines."),
        ("Bigtable (2006) -> Google Cloud Bigtable & Amazon DynamoDB: ", "Introduced sparse, multi-dimensional sorted maps on SSTables. Modern cloud NoSQL services decouple compute from storage, automate shard balancing, and offer global multi-region active replication.")
    ]
    for b_title, b_desc in bullets4:
        p = tf4.add_paragraph()
        p.space_after = Pt(16)
        run1 = p.add_run()
        run1.text = b_title
        run1.font.bold = True
        run1.font.size = Pt(14)
        run1.font.color.rgb = NAVY
        run2 = p.add_run()
        run2.text = b_desc
        run2.font.size = Pt(14)
        run2.font.color.rgb = SLATE

    # -------------------------------------------------------------
    # Slide 5: Platform Comparison (IaaS vs PaaS)
    # -------------------------------------------------------------
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Platform Comparison: AWS EC2 (IaaS) vs. Google Cloud Run (PaaS)")
    tb5 = s5.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.7), Inches(5.0))
    tf5 = tb5.text_frame
    tf5.word_wrap = True

    bullets5 = [
        ("AWS EC2 (IaaS): ", "Requires manual OS patching, Linux kernel maintenance, systemd scripts, and Application Load Balancer setup. Cannot scale to zero. Monthly cost: ~$30.86 USD (~MYR 138/mo)."),
        ("Google Cloud Run (PaaS): ", "Fully managed serverless container execution. Zero OS management, instant cold starts (<2s), native scale-to-zero when idle, and automated multi-AZ failover. Monthly cost: ~$9.38 USD (~MYR 42/mo)."),
        ("Pricing Impact: ", "Cloud Run free tier (2M requests, 360k vCPU-s) completely absorbs survey request compute. Overall monthly expenditure reduced by over 69%."),
        ("Recommendation: ", "Google Cloud Run firmly chosen. Frees the 3-person IT team from infrastructure chores to focus 100% on software quality and PDPA compliance.")
    ]
    for b_title, b_desc in bullets5:
        p = tf5.add_paragraph()
        p.space_after = Pt(14)
        run1 = p.add_run()
        run1.text = b_title
        run1.font.bold = True
        run1.font.size = Pt(14)
        run1.font.color.rgb = NAVY
        run2 = p.add_run()
        run2.text = b_desc
        run2.font.size = Pt(14)
        run2.font.color.rgb = SLATE

    # -------------------------------------------------------------
    # Slide 6: End-to-End System Architecture (Part B-II)
    # -------------------------------------------------------------
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Complete Cloud Architecture for Company A")
    if os.path.exists("screenshots/arch_diagram_partB.png"):
        s6.shapes.add_picture("screenshots/arch_diagram_partB.png", Inches(0.8), Inches(1.55), width=Inches(7.6))
    tb6 = s6.shapes.add_textbox(Inches(8.6), Inches(1.6), Inches(4.1), Inches(5.3))
    tf6 = tb6.text_frame
    tf6.word_wrap = True

    bullets6 = [
        ("Edge & Security: ", "Cloud Load Balancing (TLS 1.3) + Cloud Armor WAF."),
        ("App Tier: ", "Google Cloud Run auto-scales 0 -> 20 instances (50 rps peak)."),
        ("Live Store: ", "Cloud SQL PostgreSQL for OLTP writes & fast ID lookups."),
        ("Batch & Export: ", "Nightly Cloud Run Job exports CSVs to GCS."),
        ("PDPA & IAM: ", "Google IAP MFA + KMS AES-256 + 3-year lifecycle purge.")
    ]
    for b_title, b_desc in bullets6:
        p = tf6.add_paragraph()
        p.space_after = Pt(10)
        run1 = p.add_run()
        run1.text = b_title
        run1.font.bold = True
        run1.font.size = Pt(12.5)
        run1.font.color.rgb = NAVY
        run2 = p.add_run()
        run2.text = b_desc
        run2.font.size = Pt(12.5)
        run2.font.color.rgb = SLATE

    # -------------------------------------------------------------
    # Slide 7: Practical Implementation (Part C-I Prototype)
    # -------------------------------------------------------------
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Practical Prototype Implementation & Demonstration")
    tb7 = s7.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(5.8), Inches(5.3))
    tf7 = tb7.text_frame
    tf7.word_wrap = True

    bullets7 = [
        ("Stack: ", "Python 3.13, Flask 3.1.2, SQLite 3, rotating logger."),
        ("Validation: ", "Accepts Good/OK/Poor; rejects Gd, 5, Excellent (HTTP 400)."),
        ("Persistence: ", "100% retained in survey.db across cold restarts."),
        ("Logging: ", "Captures IP, timestamps, rejects & commits in survey_service.log."),
        ("Export: ", "Generates survey_export_daily.csv for XMDrive upload.")
    ]
    for b_title, b_desc in bullets7:
        p = tf7.add_paragraph()
        p.space_after = Pt(12)
        run1 = p.add_run()
        run1.text = b_title
        run1.font.bold = True
        run1.font.size = Pt(13)
        run1.font.color.rgb = NAVY
        run2 = p.add_run()
        run2.text = b_desc
        run2.font.size = Pt(13)
        run2.font.color.rgb = SLATE
    if os.path.exists("screenshots/02_admin_portal_table.png"):
        s7.shapes.add_picture("screenshots/02_admin_portal_table.png", Inches(6.8), Inches(1.65), width=Inches(5.8))

    # -------------------------------------------------------------
    # Slide 8: Big Data Processing & Verification (Part C-II)
    # -------------------------------------------------------------
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "Distributed Data Processing: Table 2 Hand Trace & PySpark")
    tb8 = s8.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(5.8), Inches(5.3))
    tf8 = tb8.text_frame
    tf8.word_wrap = True

    bullets8 = [
        ("Table 2 Hand Trace: ", "12 raw records -> excluded duplicate r07 & invalid r11 Gd -> Good: 5, OK: 3, Poor: 2 (10 valid)."),
        ("Extended Dataset: ", "38 records (3 duplicates + 4 invalid values removed)."),
        ("PySpark Execution: ", "3 partitions, deduplication, domain filter & aggregation."),
        ("Verified Counts: ", "Good: 17, OK: 8, Poor: 6 (Total: 31) — 100% matched."),
        ("Spark vs MapReduce: ", "In-memory DAG avoids MapReduce disk I/O overhead.")
    ]
    for b_title, b_desc in bullets8:
        p = tf8.add_paragraph()
        p.space_after = Pt(12)
        run1 = p.add_run()
        run1.text = b_title
        run1.font.bold = True
        run1.font.size = Pt(13)
        run1.font.color.rgb = NAVY
        run2 = p.add_run()
        run2.text = b_desc
        run2.font.size = Pt(13)
        run2.font.color.rgb = SLATE
    if os.path.exists("screenshots/05_terminal_pyspark_verification.png"):
        s8.shapes.add_picture("screenshots/05_terminal_pyspark_verification.png", Inches(6.8), Inches(1.65), width=Inches(5.8))

    # -------------------------------------------------------------
    # Slide 9: Reflection, Limitations & Lessons Learnt
    # -------------------------------------------------------------
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "Critical Evaluation, Lessons Learnt & Future Improvements")
    tb9 = s9.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.7), Inches(5.0))
    tf9 = tb9.text_frame
    tf9.word_wrap = True

    bullets9 = [
        ("Distributed Processing Reality: ", "At 500 records/day (~500 KB), Company A does NOT need distributed computing. A single SQL query runs in <2 ms; deploying Spark is educational but architecturally redundant at this scale."),
        ("Problem Encountered & Fix: ", "SQLite database concurrency locking occurred during burst test loads. Resolved via connection pooling and designing production storage around PostgreSQL."),
        ("Prototype Limitation: ", "Local prototype lacks multi-tenant authentication and automated cloud storage syncing."),
        ("Proposed Future Enhancement: ", "Transitioning to an event-driven serverless architecture using Google Cloud Pub/Sub and BigQuery for real-time customer sentiment analytics.")
    ]
    for b_title, b_desc in bullets9:
        p = tf9.add_paragraph()
        p.space_after = Pt(14)
        run1 = p.add_run()
        run1.text = b_title
        run1.font.bold = True
        run1.font.size = Pt(14)
        run1.font.color.rgb = NAVY
        run2 = p.add_run()
        run2.text = b_desc
        run2.font.size = Pt(14)
        run2.font.color.rgb = SLATE

    # -------------------------------------------------------------
    # Slide 10: Conclusion & Q&A
    # -------------------------------------------------------------
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "Summary & Conclusion")
    tb10 = s10.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.7), Inches(5.0))
    tf10 = tb10.text_frame
    tf10.word_wrap = True

    p = tf10.paragraphs[0]
    p.text = "Key Takeaways:"
    p.font.bold = True
    p.font.size = Pt(18)
    p.font.color.rgb = NAVY
    p.space_after = Pt(12)

    conclusions = [
        "1. Google Cloud Run provides the optimal balance of zero operational overhead, rapid elasticity (0->50 rps), and cost efficiency ($9.38/month vs $30.86/month on AWS EC2).",
        "2. Strict validation and idempotent data cleaning are critical for robust Big Data aggregation pipelines.",
        "3. Right-sizing technology is paramount: big data frameworks like Spark excel at terabyte/petabyte scale but simpler relational engines are vastly superior for kilobyte-scale workloads.",
        "4. Fully compliant with XMUM SWE309 learning outcomes (CLO1–CLO4), NIST guidelines, and Malaysia PDPA standards."
    ]
    for c in conclusions:
        p_c = tf10.add_paragraph()
        p_c.text = c
        p_c.font.size = Pt(14)
        p_c.font.color.rgb = SLATE
        p_c.space_after = Pt(10)

    p_qa = tf10.add_paragraph()
    p_qa.text = "\nThank you! We welcome questions from the lecturer and peers."
    p_qa.font.size = Pt(18)
    p_qa.font.bold = True
    p_qa.font.color.rgb = DARK_BLUE

    output_path = "GrpL_ASG_SWE309_Slides.pptx"
    try:
        prs.save(output_path)
        print(f"Presentation saved successfully to: {output_path}")
    except PermissionError:
        output_path = "GrpL_ASG_SWE309_Slides_Updated.pptx"
        prs.save(output_path)
        print(f"Original file was open; saved updated presentation to: {output_path}")

if __name__ == "__main__":
    build_presentation()
