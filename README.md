#  KAFKA -> CLICKHOUSE -> SUPERSET
Run docker compose up -d to have all set up

- first, generate data by running generate_data.py
- run create_clickhouse_table to have a clickhouse tables with kafka engine that read directly from kafka topics
- go to superse UI and select clickhouse as source and enter the container name (since both are in container and connected by docker network) and port
- query and have it displayed

There is an example of superset query that will display STACKED BAR CHART TOP 10 URLS BY TOTAL ACTIVITIES WITH EACH TYPE OF ACTIVITY COUNT

One extra thing:
  - the minio.xml is an extra config for clickhouse that will spill parts to minio (or s3) when there's only 20% left of storage internally
