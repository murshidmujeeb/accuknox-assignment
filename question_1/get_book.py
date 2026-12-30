import requests
import sqlite3
con = sqlite3.connect("books.db")

cur=con.cursor()
    
cur.execute("CREATE TABLE  IF NOT EXISTS books(title, author, year, Unique(title, author, year))")

r=requests.get("http://127.0.0.1:8000/books")
books=r.json()["books"]

for i in books:
    if i["year"] is None:
        continue
    else:
        cur.execute("INSERT or ignore INTO books(title, author, year) VALUES(?, ?, ?)", (i['title'], i['author'], i['year']))

cur.execute("SELECT * FROM books")
cursor=cur.fetchall()
for row in cursor:
    print(row)

    
con.commit()
con.close()

