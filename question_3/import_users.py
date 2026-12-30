import csv
import sqlite3


con=sqlite3.connect("users.db")
cur=con.cursor()

cur.execute("drop table if exists users")
cur.execute("Create table users(name,email, unique(email))")
with open('users.csv', newline='') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        if row['email'] == '':
            row['email'] = None
        if row['name'] == '':
            continue
        cur.execute("insert or ignore into users(name,email) values(?,?)", (row['name'], row['email']))

cur.execute("SELECT * FROM users")
cursor=cur.fetchall()
for row in cursor:
    print(row)



con.commit()
con.close()
