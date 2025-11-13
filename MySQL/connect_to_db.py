import mysql.connector

# Connect to MySQL
mydb = mysql.connector.connect(
    host="localhost",      # server name
    user="root",           # MySQL username
    password="password",  # MySQL password
    database="sql_hr"      # database name
)

print("Connection successful!")

mycursor = mydb.cursor()

mycursor.execute("""
CREATE TABLE IF NOT EXISTS students1 (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT
)
""")

print("✅ Table created successfully!")

sql = "INSERT INTO students1 (name, age) VALUES (%s, %s)"
values = [("Raj", 21), ("Neha", 22), ("Karan", 20)]

mycursor.executemany(sql, values)  # Insert multiple rows
mydb.commit()  # Save changes

print(mycursor.rowcount, "records inserted!")




