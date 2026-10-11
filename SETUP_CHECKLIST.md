# Beginner Setup Checklist

## One-time setup
- [ ] Install Docker Desktop for Windows.
- [ ] Start Docker Desktop and wait until it is running.
- [ ] Copy this project to a simple folder such as `C:\healthcare_bigdata_project`.
- [ ] Open the folder and double-click `01_START_STACK.bat`.
- [ ] Wait 30–60 seconds.

## Build the project in this exact order
- [ ] `02_GENERATE_DATA.bat`
- [ ] `03_LOAD_HDFS.bat`
- [ ] `04_RUN_HIVE.bat`
- [ ] `05_RUN_MAPREDUCE.bat`
- [ ] `06_RUN_SPARK.bat`
- [ ] `07_LOAD_MONGODB.bat`
- [ ] `08_OPEN_DASHBOARD.bat`

## Browser checks
- [ ] http://localhost:9870 — NameNode
- [ ] http://localhost:8088 — YARN ResourceManager
- [ ] http://localhost:8080 — Spark Master
- [ ] http://localhost:8081 — Spark Worker
- [ ] http://localhost:10002 — HiveServer2 UI
- [ ] http://localhost:8501 — Streamlit dashboard

## Screenshots to capture
- [ ] NameNode showing healthy DataNode
- [ ] HDFS raw folders
- [ ] Hive `SHOW TABLES` or query output
- [ ] YARN completed MapReduce application
- [ ] Spark Master showing a worker
- [ ] MongoDB collections/document counts
- [ ] Dashboard full view
- [ ] One dashboard chart with an observed insight

## Submission package
- [ ] PDF report
- [ ] Source code/scripts
- [ ] Screenshots
- [ ] Architecture diagram
- [ ] Dataset description / data dictionary
- [ ] Dashboard screenshots
- [ ] References
- [ ] Presentation slides
- [ ] Viva preparation
