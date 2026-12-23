# ETL Isn't Dead: Why AI Agents Need Real-Time Data Pipelines

Video ID: `uvnB5U1Iego`

## Summary
The video argues that ETL (Extract, Transform, Load) is not obsolete — it has evolved to meet the demands of AI agents that operate at machine speed and require real-time, trusted data. Using a relatable home utility scenario, the presenter explains how a "streamhouse" architecture continuously runs the transform step on streaming data via Apache Kafka and Apache Flink, rather than on a schedule. This gives AI agents a current, validated view of system state without the latency of batch jobs or the wastefulness of loading raw data into a warehouse first.

## Key insights
- **Batch ETL and ELT both fail AI agents** — batch jobs run on a schedule (often nightly), so by the time data is available, the moment to act has passed; ELT loads raw data into the warehouse unfiltered, incurring cost on every clean and join even for data never used.
- **AI agents operate at machine speed, not human speed** — with batch pipelines, a human could catch a bad number before anyone acted on it; agents act the instant data changes, so data quality checks must happen in the stream, not after the fact.
- **The "streamhouse" pattern keeps ETL alive** — it runs the five steps (Capture, Transport, Transform, Govern, Serve) continuously, so the transform still sits between extract and load, just streaming instead of scheduled.
- **Change Data Capture (CDC) + Apache Kafka handle capture and transport** — every insert, update, and delete in source databases becomes an event written to a named Kafka topic, preserving order and allowing multiple consumers (transform, warehouse, etc.) to read the same events independently at their own pace.
- **Apache Flink replaces the scheduled batch job** — a single SQL statement runs continuously, joining meter readings to account and weather data as each event arrives and updating a result table in real time rather than waiting for the next scheduled run.
- **Governance via schema enforcement and dead-letter queues** — each topic has an agreed schema; records that fail validation are routed to a dead-letter queue rather than propagating bad data downstream to agents.
- **DevOps practices apply directly** — Flink statements live in git, go through pull request review, can be tested like a dbt model, and are deployed via CI/CD, making streaming pipelines as maintainable as traditional batch pipelines.
- **A single transform serves both agents and the warehouse** — the finished view is consumed by the AI agent and also written to downstream warehouses, ensuring analytics teams and agents work from the same numbers.