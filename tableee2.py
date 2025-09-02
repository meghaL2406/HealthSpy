import mysql.connector
con=mysql.connector.connect(host='localhost',
                            user='root',
                            password='rahul',
                            database='touristry')
cur=con.cursor()

cur.execute("create table inform(destination varchar(50)),days varchar(100),price varchar(100),tour varchar(1000))")
con.commit()
con.close()
print("table created")
