import mysql.connector

# === CONFIGURATION ===
host = 'my-first-aws-db-sql.cada6saqss73.us-east-1.rds.amazonaws.com'      # e.g., mydb.xxxxxxx.us-east-1.rds.amazonaws.com
user = 'admin'                   # your master username
password = 'Vinaysaivenkat'

# === CONNECT TO MYSQL ===
conn = mysql.connector.connect(
    host=host,
    user=user,
    password=password
)
cursor = conn.cursor()

# === CREATE DATABASE ===
db_name = 'TestDB'
cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
print(f"✅ Database '{db_name}' created successfully!")

# === USE DATABASE ===
cursor.execute(f"USE {db_name}")

# === CREATE TABLE ===
cursor.execute("""
CREATE TABLE IF NOT EXISTS Employees (
    ID INT PRIMARY KEY AUTO_INCREMENT,
    Name VARCHAR(50),
    Role VARCHAR(50)
)
""")
print("✅ Table 'Employees' created successfully!")

# === INSERT SAMPLE DATA ===
cursor.execute("INSERT INTO Employees (Name, Role) VALUES ('Alice', 'Developer')")
cursor.execute("INSERT INTO Employees (Name, Role) VALUES ('Bob', 'Tester')")
cursor.execute("INSERT INTO Employees (Name, Role) VALUES ('Charlie', 'Manager')")
conn.commit()
print("✅ Sample data inserted!")

# === SELECT DATA ===
cursor.execute("SELECT * FROM Employees")
rows = cursor.fetchall()
for row in rows:
    print(row)

# === CLOSE CONNECTION ===
conn.close()
print("🔒 Connection closed.")
