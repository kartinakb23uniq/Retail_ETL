import sqlite3

# Connect to the SQLite database
connection = sqlite3.connect("data/retail.db")

# Read SQL queries from the file
with open("sql/analysis.sql", "r") as file:
    sql_queries = file.read()

# Execute each SQL query separately
for query in sql_queries.split(";"):
    if query.strip():
        print("\nSQL Query Result:")
        cursor = connection.execute(query)

        if cursor.description:
            columns = [column[0] for column in cursor.description]
            print(columns)

            for row in cursor.fetchall():
                print(row)

connection.close()