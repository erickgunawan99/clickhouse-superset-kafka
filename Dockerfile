FROM apache/superset:latest

USER root

# Install clickhouse-connect and dependencies to system Python
RUN pip install clickhouse-connect

# Copy packages to venv where Superset can find them
RUN cp -r /usr/local/lib/python3.10/site-packages/clickhouse_connect* /app/.venv/lib/python3.10/site-packages/ && \
    cp -r /usr/local/lib/python3.10/site-packages/lz4* /app/.venv/lib/python3.10/site-packages/ && \
    cp -r /usr/local/lib/python3.10/site-packages/zstandard* /app/.venv/lib/python3.10/site-packages/ && \
    cp -r /usr/local/lib/python3.10/site-packages/certifi* /app/.venv/lib/python3.10/site-packages/ && \
    cp -r /usr/local/lib/python3.10/site-packages/pytz* /app/.venv/lib/python3.10/site-packages/ && \
    cp -r /usr/local/lib/python3.10/site-packages/urllib3* /app/.venv/lib/python3.10/site-packages/

# Stay as root for runtime (or switch back to superset user if you prefer)
USER superset