# MapReduce Demonstration

This Hadoop Streaming example counts the number of lab tests for each department.

Mapper: reads each CSV lab record and emits `department -> 1`.
Reducer: receives grouped department keys and sums the 1s.

The job is submitted to YARN so the demo shows the Map -> Shuffle/Sort -> Reduce flow.
