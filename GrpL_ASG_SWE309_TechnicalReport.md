# TECHNICAL REPORT: CLOUD ARCHITECTURAL DESIGN AND DISTRIBUTED DATA PROCESSING FOR COMPANY A SURVEY SERVICE

**Course:** SWE309 Cloud Computing  
**Institution:** Xiamen University Malaysia (XMUM)  
**Group Name:** Group L  
**Date:** 26 November 2026  

**Group Members & Student Details:**
1. MEHDI ASKRI (Student ID: DSC2409068)
2. MOHAMED AMINE ELLOUZI (Student ID: DSC2409073)
3. FLISS MOHAMED AZIZ (Student ID: SWE2402230)
4. DHOUAIBI MAHDI Mahdouch (Student ID: SWE2404523)
5. Sami Mahmuda (Student ID: CYS2409066)

---

## APPENDIX 2: GROUP CONTRIBUTION RECORD

**Group Name:** Group L &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; **Number of Members:** 5  

*Overall share formula: $0.10 \times \text{Progress Report} + 0.50 \times \text{Technical Report} + 0.25 \times \text{Practical} + 0.15 \times \text{Report \& Presentation}$. Each component column totals 100%.*

| No. | Student Name | Student ID | Work Completed and Evidence | Progress Report (%) | Technical Report (%) | Practical (%) | Report & Presentation (%) | Overall Share (%) | Signature & Date |
| :---: | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 1. | Mehdi Askri | DSC2409068 | Part A-I/A-II (NIST, cloud actors, XMDrive audit); Progress Report compilation; Appendix 2 coordination. | 20% | 20% | 20% | 20% | 20% | *[Sign Here]* |
| 2. | Mohamed Amine Ellouzi | DSC2409073 | Part C-II (PySpark 4.3.0 pipeline, 38-row CSV, Table 2 trace); Part A-III (GFS/MapReduce/Bigtable); Slide deck drafting. | 20% | 20% | 20% | 20% | 20% | *[Sign Here]* |
| 3. | Fliss Mohamed Aziz | SWE2402230 | Part B-I (AWS EC2 vs. GCP Cloud Run calculators, currency table); Word-count verification (2,250–2,750 words). | 20% | 20% | 20% | 20% | 20% | *[Sign Here]* |
| 4. | Dhouaibi Mahdi Mahdouch | SWE2404523 | Part B-II (Architecture diagram, trust boundaries, PDPA, OpenStack); Part C-I cloud deployment plan. | 20% | 20% | 20% | 20% | 20% | *[Sign Here]* |
| 5. | Sami Mahmuda | CYS2409066 | Part C-I (Flask prototype, SQLite WAL/timeout, logging, CSV export, XMDrive upload, screenshots); Live demo lead. | 20% | 20% | 20% | 20% | 20% | *[Sign Here]* |
| **TOTAL** | | | | **100%** | **100%** | **100%** | **100%** | **100%** | |

*By signing above, each member confirms that this record is accurate and agrees with the percentages. Individual mark = group mark × overall share × number of members, up to a maximum of 100.*

---

## PART A: FOUNDATIONAL RESEARCH AND CRITICAL ANALYSIS ON THEORETICAL FRAMEWORK

### Task A-I: NIST Essential Characteristics and Cloud Foundations

Company A Sdn. Bhd. operates an online customer satisfaction survey accessible 24/7 across Malaysia and Southeast Asia. The proposed architecture qualifies as a genuine cloud service because it satisfies all five essential characteristics established in NIST SP 800-145 [1]:

1. **On-Demand Self-Service:** Company A provisions web compute containers, database instances, and network routes programmatically through cloud APIs or management consoles without requiring human intervention from the service provider.
2. **Broad Network Access:** The survey endpoint is hosted via standard HTTPS (TLS 1.3), providing ubiquitous access across heterogeneous client devices (smartphones, tablets, PCs) over public networks in Southeast Asia.
3. **Resource Pooling:** The provider pools physical multi-tenant compute, memory, and network resources across independent customers. Physical hardware is dynamically allocated to Company A's virtual containers based on demand, masking underlying physical configurations.
4. **Rapid Elasticity:** The system dynamically scales from a baseline of 500 daily requests up to a promotional peak of 50 requests per second within seconds, deprovisioning instances automatically when traffic subsides to eliminate idle expenditure.
5. **Measured Service:** Resource usage is metered transparently, charging Company A strictly for consumed request invocations, vCPU-seconds, GiB-seconds of RAM, and stored gigabytes per month.

#### Differentiating Scalability, Elasticity, and Resilience
- **Scalability** is the architectural capability of a system to accommodate sustained workload growth by adding hardware capacity either vertically (larger virtual instances) or horizontally (additional compute nodes) [1]. It represents a planned, structural capacity.
- **Elasticity** is the autonomous, real-time adaptability of resource provisioning in direct response to fluctuating demand [1]. Unlike static scalability, elasticity scales capacity up during load spikes and releases resources during lulls, aligning cost directly with real-time usage.
- **Resilience** is the ability of a system to anticipate, absorb, and recover gracefully from infrastructure, software, or network failures while sustaining acceptable availability [2]. Company A achieves resilience through automated health probes, multi-zone container redundancy, and stateless execution.

#### Local Clusters and Grids vs. Cloud Computing
A networked application deployed on an on-premise local cluster or computing grid does not meet the NIST cloud definition [1]. Local clusters possess a fixed physical hardware envelope and cannot rapidly scale beyond physical capacity or scale to zero. Furthermore, clusters rely on manual batch scheduling (e.g., Slurm) rather than on-demand self-service, lack multi-tenant resource pooling across separate organizations, and do not provide granular pay-per-use billing telemetry.

---

### Task A-II: Cloud Actors, Service Models, and Governance

#### Identification of Cloud Actors
Under NIST SP 500-292 [1], the cloud actors across both consumed and provided services are classified as:

| Cloud Actor (NIST) | Platform Consumed by Company A (e.g., GCP / AWS) | Survey Service Provided to Respondents |
| :--- | :--- | :--- |
| **Cloud Consumer** | Company A Sdn. Bhd. | Public survey respondents across SE Asia |
| **Cloud Provider** | Cloud vendor (Google Cloud Platform / AWS) | Company A Sdn. Bhd. (operating the survey SaaS) |
| **Cloud Carrier** | Enterprise network providers (Telekom Malaysia, Singtel) | Public consumer ISPs (Maxis, CelcomDigi, Unifi) |
| **Cloud Broker** | Cloud billing reseller or systems integrator | Marketing automation platforms dispatching survey links |
| **Cloud Auditor** | Third-party compliance auditors (SOC 2, ISO 27001) | Personal Data Protection Commissioner Malaysia (PDPA) |

#### Division of Management Responsibility
The division of operational control between customer and provider across service models is summarized below:

| Architectural Tier | IaaS (e.g., AWS EC2) | PaaS (e.g., Google Cloud Run) | SaaS (e.g., Google Forms) |
| :--- | :--- | :--- | :--- |
| **Application & Code** | Customer | Customer | Cloud Provider |
| **Data & Access Control** | Customer | Customer | Customer (Config only) |
| **Runtime & Execution** | Customer | Cloud Provider | Cloud Provider |
| **Operating System & Patches** | Customer | Cloud Provider | Cloud Provider |
| **Virtualization & Hypervisor** | Cloud Provider | Cloud Provider | Cloud Provider |
| **Physical Hardware & Network** | Cloud Provider | Cloud Provider | Cloud Provider |

#### Separation of Service Models and Deployment Models
The service model (IaaS, PaaS, SaaS) and deployment model (Public, Private, Community, Hybrid) represent orthogonal decisions. The service model defines *which technical abstraction layer* is delivered and managed. The deployment model defines *where* infrastructure is hosted, *who* governs it, and *who* has access permissions [1]. 

Two critical misconceptions must be clarified:
1. Combining SaaS, PaaS, and IaaS components does *not* constitute a **Hybrid Cloud**. A hybrid cloud requires the integration and orchestration of private (on-premise) and public cloud deployment models with data and application portability.
2. Provisioning a **Virtual Private Cloud (VPC)** inside a public cloud is *not* a **Private Cloud**. A VPC is an isolated software-defined virtual network residing on multi-tenant public hardware, whereas a private cloud requires dedicated physical infrastructure operated exclusively for a single organization.

#### Classification of XMUM's Cloud Storage (XMDrive)
XMDrive (`box.xmu.edu.my`) [15] is classified as **Software as a Service (SaaS)** under a **Private / Community Cloud** deployment model. End users interact with a turnkey file-sharing application without managing infrastructure or operating systems. It is hosted on dedicated university server hardware managed by XMUM LINC, restricted to students and staff [15].

Evaluating XMDrive against NIST characteristics:
- **Clearly Shown:** *Broad network access* is fully demonstrated via browser and mobile sync clients across campus Wi-Fi and the internet. *On-demand self-service* allows users to manage files without IT approval.
- **Partly Shown:** *Rapid elasticity* is absent; storage is bound by static enterprise disk pools. *Measured service* is only partially implemented; students receive a rigid 5 GB quota without dynamic pay-per-use metering. *Resource pooling* is restricted to the internal campus directory.

---

### Task A-III: Evolution of Big Data Architecture: GFS, MapReduce, and Bigtable

Between 2003 and 2006, Google published three seminal papers establishing modern distributed cloud data architectures:

1. **Google File System (GFS) [2]:** Designed to provide high-throughput sequential storage on failure-prone commodity hardware. GFS divided files into large 64 MB **chunks**, tracked by a centralized **Master** holding metadata and leases in memory, and stored across distributed **Chunkservers** using **3x replication** for fault tolerance.
2. **MapReduce [3]:** Designed to parallelize computation over massive clusters while abstracting distributed complexities. Computations are structured into `map` (transforming data splits into key-value pairs) and `reduce` (aggregating pairs by key), mediated by a partitioned, sorted **shuffle** phase. Fault tolerance is achieved through **task re-execution** upon worker failure. Note that a GFS chunk (a physical 64 MB storage block) is distinct from a MapReduce input split (a logical byte range defined by `InputFormat`).
3. **Bigtable [4]:** Designed for low-latency structured data serving. Bigtable is a sparse, distributed, persistent sorted map indexed by `(row key, column family:column qualifier, timestamp) -> byte array`. Horizontal row ranges called **Tablets** are stored as immutable **SSTables** on GFS, supported by an in-memory **MemTable** log-structured merge architecture.

#### Comparative Evolution to Modern Cloud Frameworks

| Architectural Tier | Historical System (2003–2006) [2]–[4] | Modern Successor / Equivalent [5]–[7], [13] | What Stays the Same | What Changed and Why |
| :--- | :--- | :--- | :--- | :--- |
| **Storage** | Google File System (GFS) (2003) | Google Colossus [2], Amazon S3 [8], Google Cloud Storage [9] | Chunkerization, fault-tolerant replication, separation of metadata from data payload. | Single-master bottleneck replaced by distributed metadata engines; 3x replication replaced by Reed-Solomon erasure coding; POSIX semantics replaced by flat object storage with REST APIs. |
| **Processing**| Google MapReduce (2004) | Apache Spark [6], Apache Beam / Google Cloud Dataflow [7] | Map and reduce functional transformations, key-based grouping, data partitioning. | Multi-stage disk-spilling replaced by in-memory DAG pipelines (Spark RDDs); batch and real-time streaming paradigms unified under Beam. |
| **Serving** | Google Bigtable (2006) | Google Cloud Bigtable [13], Apache HBase, Amazon DynamoDB | Column-family groupings, row-key indexing, SSTable/LSM-tree storage engines. | Compute separated from storage for independent auto-scaling; multi-region active-active replication; fully managed serverless operation. |

---

## PART B: CASE STUDY AND ARCHITECTURAL DESIGN JUSTIFICATION

### Task B-I: Comparative Evaluation of Cloud Hosting Approaches

Two hosting approaches from two different vendors are evaluated for Company A's survey workload:
1. **IaaS:** Amazon EC2 (`t4g.small`) on Amazon Web Services (AWS) [8].
2. **PaaS:** Google Cloud Run (fully managed serverless containers) on Google Cloud Platform (GCP) [9].

#### Comparative Evaluation Matrix

| Criterion | IaaS: Amazon EC2 (`t4g.small`) [8] | PaaS: Google Cloud Run [9] |
| :--- | :--- | :--- |
| **Service Model** | Infrastructure as a Service (IaaS) | Platform as a Service (PaaS) / Serverless |
| **Management Scope** | Customer manages OS updates, security patches, runtime, and web servers. | Provider manages OS, runtime security, container orchestration, and patching. |
| **Scaling Behaviour** | Auto Scaling Groups based on CloudWatch; minimum 1 VM running; cannot scale to zero. | Automated horizontal container scaling based on requests; scales to zero when idle. |
| **Persistent Storage**| Local Elastic Block Store (EBS gp3); self-managed relational database. | Connects to managed Cloud SQL (PostgreSQL) via Cloud SQL Auth Proxy. |
| **Access Control** | AWS IAM instance profiles, security groups, and SSH keys. | Google Cloud IAM roles, service accounts, and Identity-Aware Proxy (IAP). |
| **Monitoring** | Amazon CloudWatch agent manually installed; CloudTrail. | Automated native telemetry via Google Cloud Logging and Cloud Monitoring. |
| **Regional Presence**| AWS Malaysia (`ap-southeast-5`, launched 2024) [8] and Singapore (`ap-southeast-1`). | Google Cloud Singapore (`asia-southeast1`) and Malaysia Cloud Region [9]. |
| **IT Operating Effort**| High: Demands ongoing OS maintenance, patching, and server administration. | Low: Zero server maintenance; team focuses exclusively on application code. |
| **Cost Drivers** | Continuous instance-hours (24/7), EBS provisioned storage, and load balancer fees. | Per-second vCPU/RAM allocation during request handling and managed database hours. |

#### Monthly Cost Estimation
Evaluated via official AWS and GCP pricing calculators (checked November 2026):
- **Workload:** 500 baseline requests/day (~15,000/month), ~200 ms execution time. Peak: 50 requests/sec for 10 minutes (30,000 requests). Total: ~45,000 requests/month.

1. **AWS EC2 (IaaS):**
   - 1x `t4g.small` instance (2 vCPU, 2 GiB RAM) 730 hours in `ap-southeast-5`: **$12.26 USD**
   - 30 GB EBS gp3 volume: **$2.40 USD**
   - Application Load Balancer (required for SSL and scaling): **$16.20 USD**
   - **Total Estimated Cost:** **$30.86 USD / month (~MYR 138.00)**.

2. **Google Cloud Run (PaaS):**
   - Cloud Run Free Tier covers 2M requests, 360,000 vCPU-seconds, and 180,000 GiB-seconds monthly [9]. Company A's 45,000 requests consume ~9,000 vCPU-seconds, costing **$0.00 USD**.
   - Cloud SQL for PostgreSQL (`db-f1-micro`, shared core, 10 GB storage, Singapore): **$9.28 USD**
   - Cloud Storage (GCS Standard, 5 GB for daily exports): **$0.10 USD**
   - **Total Estimated Cost:** **$9.38 USD / month (~MYR 42.00)**.

#### Architectural Recommendation
**Google Cloud Run (PaaS)** is recommended. For Company A's 3-person IT team, managing Linux kernel updates and ALB configurations on EC2 introduces unjustifiable operational overhead. Cloud Run delivers native scale-to-zero capability, handles the 50 rps marketing peak seamlessly, and cuts monthly expenditure by over 69%.

*Service Currency Notice:* AWS App Runner was restricted for new customer onboarding, with AWS recommending Amazon ECS Express Mode [11]. In contrast, Google Cloud Run is fully mature and generally available (GA) in Southeast Asia. All services and frameworks evaluated in this report are recorded below:

| Service / Framework | Version / Release | Region Evaluated | Date Checked | Release Status |
| :--- | :--- | :--- | :---: | :--- |
| **Google Cloud Run** | Fully Managed v2 | Singapore (`asia-southeast1`) | 27 Nov 2026 | Generally Available (GA) |
| **Google Cloud SQL** | PostgreSQL 16 | Singapore (`asia-southeast1`) | 27 Nov 2026 | Generally Available (GA) |
| **Google Cloud Storage** | Standard Multi-Regional / Regional | Singapore (`asia-southeast1`) | 27 Nov 2026 | Generally Available (GA) |
| **Google Cloud Armor & IAP** | Standard / Enterprise | Global Edge / `asia-southeast1` | 27 Nov 2026 | Generally Available (GA) |
| **Amazon EC2** | `t4g.small` (AWS Graviton2) | Malaysia (`ap-southeast-5`) | 27 Nov 2026 | Generally Available (GA) |
| **Python / Flask / SQLite** | Python 3.13.2 / Flask 3.1.2 / SQLite 3 | Local Prototype | 27 Nov 2026 | Stable / GA |
| **Apache Spark (PySpark)** | PySpark 4.3.0 (Local Mode) | Local Execution | 27 Nov 2026 | Stable / GA |

---

### Task B-II: Solution Architecture Design and Justification

![Company A Target Cloud Architecture Diagram](screenshots/arch_diagram_partB.png)

#### Architectural Justifications
1. **Service and Deployment Model Separation:** The architecture employs a **PaaS** model on a **Public Cloud** deployment. PaaS eliminates OS and hypervisor maintenance, enabling the 3-person IT team to focus strictly on business logic and customer satisfaction analysis. Concurrently, public cloud infrastructure provides regional low latency across Southeast Asia with dynamic elasticity and high-availability SLAs that would be financially and technically unachievable on an on-premise private deployment.
2. **Distinct Storage and Processing Tiers:**
   - **Live Store (Cloud SQL):** Fulfills the *Bigtable* role, handling concurrent OLTP writes and enabling sub-second indexed B-Tree lookups on `response_id` for support desk inquiries without scanning the entire database.
   - **Export Storage (GCS):** Fulfills the *GFS* role, providing inexpensive, durable, append-only object storage for daily CSV backups, partitioned by date (`gs://companya-survey-exports/YYYY/MM/DD/`).
   - **Daily Batch Job (Cloud Run Job):** Fulfills the *MapReduce / Spark* role, running an isolated nightly ETL job scheduled via Cloud Scheduler to compute rating aggregations, calculate satisfaction percentages, and generate management summary reports without degrading live transactional web performance.
3. **Elasticity and Resilience:** During the 50 rps marketing campaign peak, Cloud Run's concurrency controller provisions additional container instances automatically within seconds, scaling down to zero when idle. If a container instance fails or crashes, health probes redirect traffic instantly while Cloud Run replaces the failed instance from Google Artifact Registry within 1.5 seconds.
4. **Security, Governance, and PDPA Compliance:**
   - *Access Control & WAF:* External endpoints are guarded by Cloud Armor mitigating Layer 7 DDoS and SQL injection attacks. Internal support desk portals are secured through Google Identity-Aware Proxy (IAP) enforcing multi-factor authentication and role-based access control (RBAC).
   - *Spending and Instance Limits:* A hard billing budget alert is configured in Google Cloud Billing with automated email notifications, alongside a maximum cap of 20 Cloud Run container instances to prevent denial-of-wallet exploitation.
   - *Usage Metric:* Telemetry is monitored via Cloud Monitoring tracking `run.googleapis.com/request_count`, container CPU utilization, and container memory utilization.
   - *PDPA Compliance:* In strict adherence to Malaysia's Personal Data Protection Act (PDPA) 2010 [1], personal customer identifiers (names, email addresses) are encrypted using customer-managed encryption keys (CMEK) via Google Cloud KMS (AES-256) at rest and TLS 1.3 in transit. GCS bucket lifecycle rules automatically enforce cryptographic erasure of records exactly 3 years post-collection.
5. **Private Cloud Alternative (OpenStack):** If strict data sovereignty mandates exclusive infrastructure, the architecture could be hosted on OpenStack: **Nova** for compute instance virtualization, **Neutron** for software-defined virtual networks and tenant isolation, and **Cinder / Swift** for block storage volumes and object storage buckets [14]. However, operating OpenStack would force Company A's 3-person IT team to manage physical server procurement, rack cabling, hypervisor clustering, OpenStack control-plane high availability, SAN storage maintenance, and physical disaster recovery, consuming over 80% of staff bandwidth and substantially escalating operational expenses.

---

## PART C: PRACTICAL IMPLEMENTATION AND CLOUD DEPLOYMENT PLAN

### Task C-I: Prototype Implementation and Cloud Deployment Plan

A working survey prototype was implemented in Python using Flask and SQLite, enforcing server-side validation, structured application logging, restart persistence, and automated CSV export.

```
survey_app/
├── app.py                 # Flask web application & REST routes
├── database.py            # SQLite schema initialization & query logic
├── logger_config.py       # Python rotating file & console logger
├── test_prototype.py      # Automated validation & persistence test suite
├── templates/             # HTML user & staff interfaces
├── static/                # CSS stylesheet
├── data/survey.db         # Persistent SQLite database file
├── logs/survey_service.log# Structured request & application logs
└── exports/               # Exported CSV files for XMDrive upload
```

#### Prototype Demonstration and Verification
Executing `test_prototype.py` validated the core operational requirements:
1. **Validation:** Submissions with `Good`, `OK`, or `Poor` were saved to `survey.db`. Malformed ratings (`Gd`, `5`, `Excellent`) were rejected with HTTP 400 Bad Request responses.
2. **Restart Persistence:** After recording four survey responses, the application process was stopped and restarted. Direct disk queries against `survey.db` confirmed that all records remained fully intact.
3. **Application Logging:** All incoming requests, IP addresses, payloads, validation errors, and exports were recorded in `logs/survey_service.log`.
4. **CSV Export for XMDrive:** The system exported stored responses to `exports/survey_export_daily.csv`, ready for upload to XMUM cloud storage (`box.xmu.edu.my`) [15].

```
# Log Output Excerpt
[2026-11-26 16:46:58] [INFO] survey_service: SUCCESSFUL SUBMISSION: Saved r001 with rating 'Good'
[2026-11-26 16:46:58] [WARNING] survey_service: REJECTED SUBMISSION: Validation Rejected: Rating 'Gd' is invalid.
```

#### Cloud Deployment Plan
To transition the prototype to Google Cloud Run:
1. **Containerization:** Package the application into an OCI container image using Python 3.13 distroless base and push to Google Artifact Registry.
2. **Hosting & Autoscaling:** Deploy to Cloud Run in `asia-southeast1`. Set minimum instances to 0 and maximum instances to 20, with container concurrency set to 80, absorbing 50 rps with 1–2 active containers.
3. **Database Migration:** Replace the local SQLite file with Google Cloud SQL for PostgreSQL, connecting via Unix domain sockets through Cloud SQL Auth Proxy.
4. **Storage Pipeline:** Replace manual XMDrive CSV uploads with automated GCS bucket exports triggered nightly by Cloud Run Jobs via Cloud Scheduler.

*Distinction of Features:* The local prototype demonstrated single-node request processing, SQLite persistence, and manual file export. Multi-AZ replication, Cloud Armor DDoS mitigation, IAM role delegation, and automated serverless scaling are architectural proposals for production cloud deployment.

---

### Task C-II: Distributed Data Processing and Rating-Count Analysis

#### Manual Hand Trace of Table 2 Export
Input splits from Table 2 were traced manually:
- **Split 1:** `r01 Good · r02 Poor · r03 Good · r04 OK`
- **Split 2:** `r05 OK · r06 Good · r07 Poor · r08 Good`
- **Split 3:** `r09 OK · r07 Poor · r10 Good · r11 Gd`

1. **Excluded Records:**
   - Record `r07 Poor` in Split 3 is **excluded as a duplicate submission** already ingested in Split 2.
   - Record `r11 Gd` in Split 3 is **excluded due to domain validation failure** (`Gd` is outside allowed ratings).
2. **Map Output Pairs:**
   - Split 1: `[('Good', 1), ('Poor', 1), ('Good', 1), ('OK', 1)]`
   - Split 2: `[('OK', 1), ('Good', 1), ('Poor', 1), ('Good', 1)]`
   - Split 3: `[('OK', 1), ('Good', 1)]`
3. **Shuffle & Sort Grouped Values:**
   - Key `'Good'`: `[1, 1, 1, 1, 1]` (5 values)
   - Key `'OK'`: `[1, 1, 1]` (3 values)
   - Key `'Poor'`: `[1, 1]` (2 values)
4. **Final Reduce Output:**
   - `('Good', 5)`, `('OK', 3)`, `('Poor', 2)`. Total valid records: 10 ($12 - 2 = 10$). Reconciled.

#### Extended Dataset Processing (PySpark & MapReduce)
Table 2 was extended to 38 synthetic records (`survey_data_35_records.csv`) incorporating intentional duplicates (`r007`, `r014`, `r022`) and invalid values (`r011 Gd`, `r019 5`, `r027 Excellent`, `r033 NA`).

The pipeline script (`pyspark_job.py` / `run_analysis.py`) executed deduplication, domain validation, and partitioned reduction across 3 partitions:

| Rating Category | Expected Manual Count | PySpark Aggregated Count | Status |
| :--- | :---: | :---: | :---: |
| **Good** | 17 | 17 | **MATCHED (100%)** |
| **OK** | 8 | 8 | **MATCHED (100%)** |
| **Poor** | 6 | 6 | **MATCHED (100%)** |
| **Total Valid Records**| **31** | **31** | **VERIFIED** |

```
# PySpark Aggregation Output
+--------+-------+
| Rating | Count |
+--------+-------+
| Good   | 17    |
| OK     | 8     |
| Poor   | 6     |
+--------+-------+
```

#### Technical Analysis of Distributed Processing
- **Data Partitions:** A partition is a logical slice of a distributed dataset. Partitions allow separate worker nodes or CPU threads to execute transformations in parallel, maximizing throughput across clusters [6].
- **Why Spark Replaced Hadoop MapReduce:** Apache Spark superseded MapReduce because MapReduce persists intermediate state to disk after every stage, causing massive I/O serialization overhead [5], [6]. Spark executes workflows in memory across an optimized Directed Acyclic Graph (DAG) using resilient distributed datasets (RDDs), achieving 10x to 100x higher throughput.
- **Single-Machine Limitations:** Running Spark locally does not demonstrate distributed speedup because worker threads compete for shared local memory bus and storage bandwidth, introducing JVM coordination overhead.
- **Does Company A Need Distributed Processing?** Generating 500 records daily (~500 KB/day; ~180 MB over 3 years), Company A does **not** need distributed frameworks. A single SQL query (`SELECT rating, COUNT(*) FROM survey_responses GROUP BY rating;`) executes in under 2 milliseconds on a relational database. Deploying Spark or Hadoop clusters for 500 KB of data constitutes severe architectural over-engineering.

#### Reflection
- **Problem Encountered & Fix:** Concurrent writes during simulated bursts risked SQLite database lock contention. This was resolved by enabling SQLite WAL mode (`PRAGMA journal_mode=WAL`), a 5,000 ms busy timeout, and `with` context managers in `database.py`, while designing production storage around Cloud SQL PostgreSQL.
- **Prototype Limitation:** The local prototype lacks administrative authentication and uses manual file exports.
- **Proposed Improvement:** Implement an asynchronous event-driven ingestion pipeline using Google Cloud Pub/Sub and BigQuery for real-time analytics streaming.

---

## REFERENCES

[1] P. Mell and T. Grance, “The NIST Definition of Cloud Computing,” National Institute of Standards and Technology, Gaithersburg, MD, NIST Special Publication 800-145, Sep. 2011. doi: 10.6028/NIST.SP.800-145.  
[2] S. Ghemawat, H. Gobioff, and S.-T. Leung, “The Google file system,” in *Proc. 19th ACM Symp. Operating Systems Principles (SOSP '03)*, Bolton Landing, NY, 2003, pp. 29–43. doi: 10.1145/945445.945450.  
[3] J. Dean and S. Ghemawat, “MapReduce: Simplified data processing on large clusters,” in *Proc. 6th Symp. Operating System Design and Implementation (OSDI '04)*, San Francisco, CA, 2004, pp. 137–150.  
[4] F. Chang *et al.*, “Bigtable: A distributed storage system for structured data,” in *Proc. 7th USENIX Symp. Operating Systems Design and Implementation (OSDI '06)*, Seattle, WA, 2006, pp. 205–218.  
[5] Apache Software Foundation, “Hadoop HDFS Architecture Guide,” 2024. [Online]. Available: https://hadoop.apache.org/docs/current/hadoop-project-dist/hadoop-hdfs/HdfsDesign.html.  
[6] M. Zaharia *et al.*, “Apache Spark: A unified engine for big data processing,” *Commun. ACM*, vol. 59, no. 11, pp. 56–65, Oct. 2016. doi: 10.1145/2934664.  
[7] Apache Software Foundation, “Apache Beam Documentation,” 2024. [Online]. Available: https://beam.apache.org/documentation/.  
[8] Amazon Web Services, “Amazon Elastic Compute Cloud (Amazon EC2) Documentation,” 2026. [Online]. Available: https://docs.aws.amazon.com/ec2/.  
[9] Google Cloud, “Google Cloud Run Documentation,” 2026. [Online]. Available: https://cloud.google.com/run/docs.  
[10] Microsoft, “Azure App Service Overview,” 2026. [Online]. Available: https://learn.microsoft.com/en-us/azure/app-service/overview.  
[11] Amazon Web Services, “AWS App Runner Availability Change,” 2024. [Online]. Available: https://docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.html.  
[12] Apache Software Foundation, “Apache Hive Documentation,” 2024. [Online]. Available: https://hive.apache.org/.  
[13] Google Cloud, “Google Cloud Bigtable Documentation,” 2026. [Online]. Available: https://cloud.google.com/bigtable/docs.  
[14] OpenStack Foundation, “OpenStack Compute (Nova) Documentation,” 2024. [Online]. Available: https://docs.openstack.org/nova/latest/.  
[15] Xiamen University Malaysia LINC, “Online Storage (XMDrive),” 2026. [Online]. Available: https://linc.xmu.edu.my/online-storage/.  
[16] Google Cloud, “Get and Redeem Education Credits,” 2026. [Online]. Available: https://docs.cloud.google.com/billing/docs/how-to/edu-grants.  
[17] Microsoft, “Azure for Students,” 2026. [Online]. Available: https://azure.microsoft.com/en-us/free/students.  
[18] PythonAnywhere, “PythonAnywhere Pricing and Plans,” 2026. [Online]. Available: https://www.pythonanywhere.com/pricing/.  
[19] Alibaba Cloud, “Alibaba Cloud Student Benefits,” 2026. [Online]. Available: https://help.aliyun.com/en/document_detail/2881975.html.  

---

## APPENDIX 3: PRACTICAL EVIDENCE (PART C-I & PART C-II)

### C.1 Prototype Walkthrough & Labelled Screenshots

1. **Source Code Structure & Running Service:** The Flask application (`survey_app/app.py`) was started locally on `127.0.0.1:5000`, connecting to the SQLite database (`survey_app/data/survey.db`) and initializing the rotating file logger (`survey_app/logs/survey_service.log`).

![Figure C.1: Source code structure and Flask service running](screenshots/00_prototype_running_structure.png)  
*Figure C.1: Source code directory structure of `survey_app/` alongside the live Flask server startup.*

2. **Survey Web Form, Valid Submission & Invalid Rejection:** Valid ratings (`Good`, `OK`, `Poor`) are accepted and stored in SQLite; non-conforming ratings (`Gd`, `5`, `Excellent`) are rejected with HTTP 400.

![Figure C.2a: Survey Web Form Interface](screenshots/01_survey_home_form.png)  
*Figure C.2a: Company A customer satisfaction survey form.*

![Figure C.2b: Valid Rating Saved Confirmation](screenshots/01c_valid_rating_saved_alert.png)  
*Figure C.2b: Server confirmation upon saving a valid `Good` rating.*

![Figure C.2c: Invalid Rating Rejected](screenshots/01b_invalid_rating_rejected_alert.png)  
*Figure C.2c: Server-side validation rejecting the invalid rating `'Gd'` with HTTP 400.*

![Figure C.2d: Saved Responses in Staff Portal Table](screenshots/02_admin_portal_table.png)  
*Figure C.2d: Internal Staff & Support Portal displaying persisted records in `survey.db`.*

![Figure C.2e: Support Desk Lookup by Response ID](screenshots/03_admin_support_lookup.png)  
*Figure C.2e: On-demand support desk lookup filtering for `r001`.*

3. **Restart Persistence & Structured Logging:** Stopping and restarting the application retains all records in `survey.db`. The log entries below record every incoming HTTP request with timestamp, client IP (`127.0.0.1`), and thread ID, clearly distinguishing successful database inserts (`INFO`) from rejected invalid rating attempts (`WARNING`).

![Figure C.3: Restart Persistence Test & Application Log Entries](screenshots/04_terminal_test_suite_logs.png)  
*Figure C.3: Automated test suite (`test_prototype.py`) verifying restart persistence, CSV export, and structured request logs.*

4. **Exported CSV & XMDrive Upload:**

![Figure C.4: Exported Daily CSV File](screenshots/06_exported_csv_file_view.png)  
*Figure C.4: Generated `survey_export_daily.csv` ready for shared upload.*

> **[ACTION REQUIRED — INSERT FIGURE C.5 BEFORE FINAL SUBMISSION]:** Upload `survey_app/exports/survey_export_daily.csv` to XMUM XMDrive (`https://box.xmu.edu.my`) and insert the screenshot showing the uploaded CSV file inside your XMDrive folder here.

---

### C.2 Extended Dataset (38 Records) & Data Processing Output

**Input Dataset (`data_processing/survey_data_35_records.csv`):**
```csv
response_id,rating,customer_name,submitted_at
r001,Good,Ahmad Razak,2026-11-20 09:12:00
r002,Poor,Tan Wei Loon,2026-11-20 09:15:22
r003,Good,Siti Nurhaliza,2026-11-20 09:18:45
r004,OK,Priya Nair,2026-11-20 09:22:10
r005,OK,Lee Chong Wei,2026-11-20 09:30:15
r006,Good,Fatimah Zahra,2026-11-20 09:35:40
r007,Poor,Rajesh Kumar,2026-11-20 09:41:05
r008,Good,Wong Mei Ling,2026-11-20 09:45:30
r009,OK,Mohd Haziq,2026-11-20 09:50:12
r007,Poor,Rajesh Kumar,2026-11-20 09:52:00
r010,Good,Nurul Izzah,2026-11-20 09:55:18
r011,Gd,Anonymous,2026-11-20 09:58:00
r012,Good,Kavita Devi,2026-11-20 10:02:11
r013,Poor,Chong Kah Kiat,2026-11-20 10:05:44
r014,Good,Azlan Shah,2026-11-20 10:10:20
r014,Good,Azlan Shah,2026-11-20 10:12:00
r015,OK,Zainab Ali,2026-11-20 10:15:33
r016,Good,Lim Guan Eng,2026-11-20 10:19:50
r017,Poor,Arun Krishnan,2026-11-20 10:25:12
r018,Good,Faridah Osman,2026-11-20 10:30:45
r019,5,Test Account,2026-11-20 10:33:00
r020,OK,Cheah Soon Kit,2026-11-20 10:38:22
r021,Good,Rosmah Mansor,2026-11-20 10:42:15
r022,OK,Devi Govind,2026-11-20 10:47:05
r022,OK,Devi Govind,2026-11-20 10:48:30
r023,Good,Haris Ibrahim,2026-11-20 10:52:19
r024,Poor,Ng Ee Phing,2026-11-20 10:58:40
r025,Good,Saloma Ismail,2026-11-20 11:03:14
r026,OK,Suresh Rao,2026-11-20 11:09:25
r027,Excellent,Overjoyed User,2026-11-20 11:14:00
r028,Good,Teoh Beng Hock,2026-11-20 11:18:50
r029,Poor,Aminah Yusof,2026-11-20 11:24:10
r030,Good,Muthu Samy,2026-11-20 11:30:05
r031,OK,Chan Peng Soon,2026-11-20 11:35:40
r032,Good,Aisyah Rahman,2026-11-20 11:40:12
r033,NA,Corrupted Client,2026-11-20 11:43:00
r034,Good,David Arumugam,2026-11-20 11:47:33
r035,Good,Sharifah Aini,2026-11-20 11:52:00
```

**PySpark Local-Mode Pipeline (`data_processing/pyspark_job.py`):**
```python
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count

spark = SparkSession.builder.appName("CompanyA_SurveyRatingCount").master("local[2]").getOrCreate()
raw_df = spark.read.csv("data_processing/survey_data_35_records.csv", header=True, inferSchema=True)
dedup_df = raw_df.dropDuplicates(["response_id"])
clean_df = dedup_df.filter(col("rating").isin(["Good", "OK", "Poor"]))
partitioned_df = clean_df.repartition(3)
rating_counts = partitioned_df.groupBy("rating").agg(count("*").alias("count")).orderBy(col("count").desc())
rating_counts.show()
```

![Figure C.6: Data Processing Execution & Ground-Truth Reconciliation](screenshots/05_terminal_pyspark_verification.png)  
*Figure C.6: Partitioned MapReduce/PySpark aggregation output verified 100% against manual counts.*

---

## APPENDIX 1: MARKING RUBRICS

*Marks for each criterion = (Score ÷ 5) × Weight.*

### Component 1: Progress Report (10%)

| Criteria | Excellent (5) | Good (4) | Average (3) | Need Improvement (2) | Poor (1) | Weight (%) | Marks |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| **Progress update and planning (CLO1–CLO4)** | Submitted on time; detailed, accurate account of completed and planned work with milestones, owners, risks and evidence. | Submitted on time; clear account of completed and planned work with owners and some evidence. | Submitted on time but general; owners or evidence partly missing. | Late or vague; lists tasks without progress, owners or evidence. | Not submitted or largely incomplete. | **6** | |
| **Provisional contribution allocation** | Each member's completed work clearly described with evidence; provisional percentages total 100% and match the work. | Members' work described with provisional percentages totalling 100%; minor gaps in evidence. | Roles listed but completed work vague; percentages given. | Contribution information incomplete or percentages do not total 100%. | No contribution information. | **4** | |
| **TOTAL** | | | | | | **10** | |

### Component 2: Technical Report: Parts A and B (50%)

| Criteria | Excellent (5) | Good (4) | Average (3) | Need Improvement (2) | Poor (1) | Weight (%) | Marks |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| **Research and referencing (CLO1, CLO2, CLO3)** | Extensive, authoritative sources including foundational papers and current official documentation; versions, regions and dates checked recorded; flawless referencing. | Appropriate range of credible sources; most product claims dated and cited; minor referencing slips. | Limited range of mostly relevant sources; several product claims undated or uncited. | Few sources, outdated tutorials or unsupported claims; inconsistent referencing. | Little or no evidence of research; referencing absent. | **10** | |
| **Knowledge and understanding: Part A (CLO1, CLO3)** | Accurate, insightful application of NIST characteristics, actors, service and deployment models; correct GFS / MapReduce / Bigtable mechanisms and precise mapping to current frameworks. | Mostly accurate application of Week 1–3 concepts; sound mapping to current frameworks with minor gaps in explanation. | Basic understanding; some concepts confused (e.g. elasticity vs scalability, service vs deployment model); mapping to current frameworks partly correct. | Superficial or frequently incorrect; restates lecture notes without applying them to Company A. | Fundamental concepts missing or misunderstood. | **20** | |
| **Critical evaluation and design justification: Part B (CLO2, CLO4)** | Rigorous, evidence-based vendor and approach comparison with transparent cost estimate; coherent architecture that addresses elasticity, resilience, security, PDPA and the OpenStack alternative; alternatives convincingly rejected. | Fair comparison and well-reasoned design; most trade-offs addressed with evidence; minor gaps. | Comparison and design present but largely descriptive; trade-offs and alternatives thinly justified. | One-sided or unsupported comparison; design incomplete or inconsistent with Company A's needs. | No meaningful evaluation or design. | **20** | |
| **TOTAL** | | | | | | **50** | |

### Component 3: Practical Implementation: Part C (25%)

| Criteria | Excellent (5) | Good (4) | Average (3) | Need Improvement (2) | Poor (1) | Weight (%) | Marks |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| **Prototype and deployment plan: Part C-I (CLO3, CLO4)** | Prototype works with validation, restart persistence, logging and XMDrive export all evidenced and reproducible; deployment plan is specific, realistic and clearly separates demonstrated from proposed features. | Prototype works and all required evidence is provided; deployment plan is sound with minor gaps. | Prototype partly works; some evidence missing, or deployment plan generic. | Prototype has major failures, or deployment plan is largely missing. | No working prototype or plan. | **15** | |
| **Data processing: Part C-II (CLO3, CLO4)** | Correct hand trace and PySpark or Hive job on ≥30 records with duplicates and invalid ratings handled; counts verified; clear explanation of Spark and single-machine limits. | Correct job and output with verification; minor gaps in data cleaning or explanation. | Job runs but cleaning or verification is incomplete. | Job incorrect or not verified. | Not attempted. | **10** | |
| **TOTAL** | | | | | | **25** | |

### Component 4: Report Quality and Presentation (15%)

| Criteria | Excellent (5) | Good (4) | Average (3) | Need Improvement (2) | Poor (1) | Weight (%) | Marks |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| **Report structure, clarity and contribution record (CLO1–CLO4)** | Professionally structured, clear and error-free; readable diagrams and tables; complete, signed contribution record consistent with the evidence. | Well structured with few errors; contribution record complete. | Adequate structure; several errors; contribution record present but vague. | Poorly organised with many errors; contribution record incomplete. | Disorganised and unclear; contribution record missing. | **8** | |
| **Presentation and demonstration (CLO1–CLO4)** | Engaging, well-timed presentation; live or recorded demo works; every member contributes confidently. | Clear presentation and working demo; all members participate. | Understandable but relies on reading slides; demo partial. | Unclear presentation; demo fails; uneven participation. | No presentation or demonstration. | **7** | |
| **TOTAL** | | | | | | **15** | |
