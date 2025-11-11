from clickhouse_driver import Client

def create_clickhouse_tables():
    client = Client(host='localhost', port=9000, user='default', password='default', database='default')
    
    # Create Kafka engine table
    client.execute('''
        CREATE TABLE IF NOT EXISTS user_events_kafka (
            id String,
            date UInt64,
            event Tuple(event_type String, url String)
        ) ENGINE = Kafka()
        SETTINGS 
            kafka_broker_list = 'kafka:9092',
            kafka_topic_list = 'user_events',
            kafka_group_name = 'clickhouse_consumer_group',
            kafka_format = 'JSONEachRow',
            kafka_num_consumers = 1
    ''')
    
    # Create MergeTree table
    client.execute('''
        CREATE TABLE IF NOT EXISTS user_events (
            id String,
            date UInt64,
            event_date DateTime,
            event_type String,
            url String,
            inserted_at DateTime DEFAULT now()
        ) ENGINE = MergeTree()
        PARTITION BY toYYYYMM(event_date)
        ORDER BY (event_date, id)
        SETTINGS storage_policy = 'default'
    ''')
    
    # Create materialized view
    client.execute('''
        CREATE MATERIALIZED VIEW IF NOT EXISTS user_events_mv TO user_events AS
        SELECT 
            id,
            date,
            toDateTime(date / 1000) AS event_date,
            event.1 AS event_type,
            event.2 AS url
        FROM user_events_kafka
    ''')
    
    print("✓ All tables created successfully")

if __name__ == "__main__":
    create_clickhouse_tables()