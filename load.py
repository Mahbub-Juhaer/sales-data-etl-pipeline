import psycopg2

def load_data(df):
    conn = psycopg2.connect(
        host="localhost",
        database="weather_db",
        user="postgres",
        password="17273"
    )

    cur = conn.cursor()

    # Create table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS avocado (
        date TIMESTAMP,
        price FLOAT,
        total_volume FLOAT,
        type TEXT,
        region TEXT
    )
    """)
    cur.execute("DELETE FROM avocado")
    
    # Insert data
    for _, row in df.iterrows():
        cur.execute("""
        INSERT INTO avocado (date, price, total_volume, type, region)
        VALUES (%s, %s, %s, %s, %s)
        """, (row["date"], row["price"], row["total_volume"], row["type"], row["region"]))

    conn.commit()
    cur.close()
    conn.close()

if __name__ == "__main__":
    from extract import extract_data
    from transform import transform_data

    raw_data = extract_data()
    df = transform_data(raw_data)

    load_data(df)

    print("Data loaded successfully!")