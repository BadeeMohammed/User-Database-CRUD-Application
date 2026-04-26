#importing
import mysql.connector
import os

password = os.getenv("MYSQL_PASSWORD")
if not password:
    raise ValueError("ERROR! Database password is not set in the environment")

#database info to connect to it
conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password=password,
        database="testdb"
    )

cursor = conn.cursor()

#sql query to create a table in database
cursor.execute("CREATE TABLE IF NOT EXISTS users( "
"id INT AUTO_INCREMENT PRIMARY KEY," \
"name VARCHAR(100)," \
"age INT)")

#taking user input
name = input("Enter name: ")
age = int(input("Enter age: "))

#inserting user input into database in the form of tables
cursor.execute("INSERT INTO users (name,age)" \
"VALUES (%s, %s)",(name,age))
conn.commit()

print("Data inserted in database successfully!")

#asking user if he wants to search any name in database
inp= input("Do you want to search any name? (yes/no): ")
if inp == "yes":
    search_name= input("Enter name to search: ")
else:
    print("Thanks for trusting on us!")
    exit(0)

#searching in database
cursor.execute("SELECT * FROM users WHERE name = %s",(search_name,))

results = cursor.fetchall()

print("\nSearch results:")

for row in results:
    print(f"ID: {row[0]}, name: {row[1]}, age: {row[2]}")


print("The Application Executed Successfully!")
cursor.close()
conn.close()