import psycopg2

# Connection string from Neon dashboard
DATABASE_URL = 'postgresql://neondb_owner:npg_XzroWu5npt4T@ep-misty-hill-a42kzdo1-pooler.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require'

try:
    # Connect to Neon Postgres
    conn = psycopg2.connect(DATABASE_URL)
    cursor = conn.cursor()

    # Create table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            email VARCHAR(100)
        );
    """)

    # Insert data
    cursor.execute("INSERT INTO users (name, email) VALUES (%s, %s)", ("Vinay", "vinay@example.com"))
    conn.commit()

    # Retrieve data
    cursor.execute("SELECT * FROM users;")
    rows = cursor.fetchall()
    for row in rows:
        print(row)

except Exception as e:
    print("Error:", e)
finally:
    if conn:
        cursor.close()
        conn.close()
        print("Connection closed.")
