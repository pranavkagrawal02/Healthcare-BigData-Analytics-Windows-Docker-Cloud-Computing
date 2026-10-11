# Viva Questions & Simple Answers

## 1. Why did you choose healthcare?
Healthcare is an approved assignment domain and it provides a realistic Big Data problem because hospitals and laboratories generate large volumes of mixed-format patient-related records.

## 2. What is the main problem statement?
To design a prototype Big Data system that stores, processes and analyzes large-scale healthcare records from hospitals and laboratories and presents useful operational insights through a dashboard.

## 3. Why not use only MySQL?
A traditional relational database can handle many workloads, but very large and heterogeneous datasets may require horizontal scaling, distributed storage and distributed processing. The assignment specifically expects these Big Data concepts to be demonstrated.

## 4. What is HDFS?
HDFS is the Hadoop Distributed File System. It stores large files across DataNodes while the NameNode manages the filesystem namespace and metadata.

## 5. What is a NameNode?
The NameNode is the HDFS master. It manages the namespace and metadata about files and blocks.

## 6. What is a DataNode?
A DataNode stores the actual HDFS data blocks and serves read/write requests.

## 7. Why are you using a pseudo-cluster?
The assignment allows a single-node or pseudo-distributed Hadoop environment. A pseudo-cluster lets us demonstrate multiple Big Data roles on one computer.

## 8. What is YARN?
YARN is Hadoop's resource-management and job-scheduling layer. In this project it supports the MapReduce execution environment.

## 9. Explain MapReduce simply.
The mapper converts each input record into a key/value pair. Hadoop groups equal keys during shuffle and sort. The reducer combines the grouped values. Our example counts lab tests by department.

## 10. What does your mapper produce?
It reads each lab record and outputs the department followed by 1, such as `Biochemistry 1`.

## 11. What does your reducer do?
It receives grouped department keys and sums the 1 values to produce the total lab-test count for each department.

## 12. What is Hive?
Hive provides a SQL interface over data stored in Hadoop. It is useful for analysts who prefer SQL-style queries.

## 13. What is Spark?
Apache Spark is a distributed data-processing engine. PySpark is the Python API used in our analytics program.

## 14. Why use Spark if MapReduce is already present?
MapReduce is included to demonstrate the classic Hadoop batch-processing model. Spark is used for broader transformations, aggregations, joins and data-quality processing in the project.

## 15. Why use MongoDB?
MongoDB demonstrates a document-oriented NoSQL database. It is useful for showing how selected healthcare entities or analytics outputs can also be represented as documents.

## 16. Why use both Hive and MongoDB?
They demonstrate different access patterns. Hive provides SQL-style analytics over HDFS data, while MongoDB provides document-oriented storage and retrieval.

## 17. What kinds of data are in your project?
Structured CSV: patients, visits and lab results. Semi-structured JSONL: clinical notes.

## 18. How did you handle privacy?
The project uses synthetic healthcare data. No real patient information should be loaded into the academic demo.

## 19. What data-quality processing did you perform?
The Spark job removes duplicate lab IDs, removes records missing key fields and recalculates a result flag using the supplied reference range.

## 20. What is Volume?
The quantity of data. Our default demonstration contains 1,000,000 laboratory-result rows plus other datasets.

## 21. What is Velocity?
The rate at which data is generated. Healthcare systems continuously generate events such as registrations, visits and results. Our prototype uses batch processing rather than streaming.

## 22. What is Variety?
The number of different data formats/types. We demonstrate CSV and JSONL.

## 23. What is Veracity?
Data quality and trustworthiness. Examples are missing fields, duplicates and inconsistent data.

## 24. What is Value?
The useful information obtained from the data, such as workload trends, abnormal-rate summaries and turnaround time.

## 25. Is this a production healthcare system?
No. It is an academic prototype for demonstrating Big Data concepts. It must not be used for clinical decisions.

## 26. What happens when data is uploaded to HDFS?
The file is stored in the HDFS filesystem managed by the NameNode and DataNode. In a multi-node cluster, data can be distributed across multiple DataNodes. This classroom setup uses one DataNode for simplicity.

## 27. Where is your processing happening?
Hive queries run in the Hadoop environment, MapReduce runs through YARN, and PySpark runs using the Spark Master and Worker services.

## 28. What does your dashboard show?
It shows KPIs, department lab volume, abnormal-test distribution, monthly trends, top tests, high-frequency abnormal-test records, clinical-note volume and MongoDB document counts.

## 29. What can be added in future?
Kafka for real-time ingestion, multiple DataNodes for a larger cluster, stronger security and access controls, healthcare interoperability standards such as FHIR, and carefully governed de-identified real-world datasets.

## 30. Why is this a Big Data project and not only a dashboard?
Because the implementation covers the complete pipeline: source data, ingestion, HDFS storage, distributed processing, Hive/MapReduce/Spark analytics, MongoDB and visualization.
