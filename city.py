import pandas as pd
import sqlite3

conn = sqlite3.connect('smth.db')

conn.execute("DROP TABLE IF EXISTS City;")

conn.execute("""
CREATE TABLE City (
    City_Id    INTEGER  PRIMARY KEY,
    City_Name  TEXT     NOT NULL UNIQUE,
    Country    TEXT     NOT NULL,
    Population INTEGER,
    Is_Capital TEXT     DEFAULT 'No'
);
""")
conn.commit()
print("Table created successfully!")


conn.execute("INSERT INTO City VALUES (1, 'Tokyo',     'Japan',      13960000, 'Yes');")
conn.execute("INSERT INTO City VALUES (2, 'Nairobi',   'Kenya',       4397000, 'Yes');")
conn.execute("INSERT INTO City VALUES (3, 'Mumbai',    'India',      20667656, 'No');")
conn.execute("INSERT INTO City VALUES (4, 'Sao Paulo', 'Brazil',     12325232, 'No');")
conn.execute("INSERT INTO City VALUES (5, 'London',    'UK',          9541000, 'Yes');")
conn.execute("INSERT INTO City (City_Id, City_Name, Country) VALUES (6, 'Sydney', 'Australia');")
conn.commit()
print("Rows inserted successfully!")

cities = pd.read_sql("SELECT * FROM City;", conn)
print(cities)
print("\n--- Testing PRIMARY KEY ---")
try:
    conn.execute("INSERT INTO City VALUES (1, 'Cario', 'Egypt', 21323000, 'Yes')")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("Rejected:", e)
    print("City_Id 1 already belong to Tokyo")

mising = pd.read_sql("""SELECT * FROM City WHERE Population IS NULL;""", conn)
print("Cities with no population ")
print(mising)

has_data = pd.read_sql("""SELECT * FROM City WHERE Population IS NOT NULL;""", conn)
print("Cities with population data:")
print(has_data)

conn.close()
