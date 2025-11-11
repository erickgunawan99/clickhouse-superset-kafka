from clickhouse_driver import Client
from datetime import datetime
 
def test_clickhouse_date_transformation():
    client = Client(host='localhost', port=9000, user='default', password='default', database='default')
    
    try:
        # Create temporary test tables (separate from production)
        print("Creating test tables...")
        
        # Temp source table (simulates Kafka input)
        client.execute('''
            CREATE TABLE IF NOT EXISTS test_user_events_source (
                id String,
                date UInt64,
                event Tuple(event_type String, url String)
            ) ENGINE = Memory
        ''')
        
        # Temp destination table (simulates MergeTree output)
        client.execute('''
            CREATE TABLE IF NOT EXISTS test_user_events_dest (
                id String,
                date UInt64,
                event_date DateTime,
                event_type String,
                url String,
                inserted_at DateTime DEFAULT now()
            ) ENGINE = Memory
        ''')
        
        # Temp materialized view (simulates the transformation)
        client.execute('''
            CREATE MATERIALIZED VIEW IF NOT EXISTS test_user_events_mv 
            TO test_user_events_dest AS
            SELECT 
                id,
                date,
                toDateTime(date / 1000) AS event_date,
                event.1 AS event_type,
                event.2 AS url
            FROM test_user_events_source
        ''')
        
        print("✓ Test tables created")
        
        # Insert test data
        print("Inserting test data...")
        test_data = [
            ('user1', 1704067200000, ('click', 'https://example.com/page1')),
            ('user2', 1704153600000, ('view', 'https://example.com/page2')),
            ('user3', 1704240000000, ('purchase', 'https://example.com/checkout'))
        ]
        
        client.execute(
            'INSERT INTO test_user_events_source (id, date, event) VALUES',
            test_data
        )
        
        # Query results
        print("Querying results...")
        results = client.execute('''
            SELECT 
                id,
                date,
                event_date,
                event_type,
                url
            FROM test_user_events_dest
            ORDER BY event_date DESC
        ''')
        
        # Assertions
        assert len(results) == 3, f"Expected 3 rows, got {len(results)}"
        
        first_row = results[0]
        
        # Check date conversion (epoch 1704240000000 = 2024-01-03 00:00:00)
        expected_date = datetime(2024, 1, 3, 0, 0, 0)
        assert first_row[2] == expected_date, f"Expected {expected_date}, got {first_row[2]}"
        assert first_row[3] == 'purchase', f"Expected purchase, got {first_row[3]}"
        assert first_row[4] == 'https://example.com/checkout'
        
        print("All assertions passed!")
        print(f"Date transformation working: {first_row[1]} ms -> {first_row[2]}")
        
    finally:
        # Cleanup always runs, even if test fails
        print("Cleaning up test tables...")
        client.execute('DROP VIEW IF EXISTS test_user_events_mv')
        client.execute('DROP TABLE IF EXISTS test_user_events_dest')
        client.execute('DROP TABLE IF EXISTS test_user_events_source')
        print("Cleanup complete")

if __name__ == "__main__":
    test_clickhouse_date_transformation()