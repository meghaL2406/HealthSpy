import mysql.connector
con=mysql.connector.connect(host='localhost',
                            user='root',
                            password='rahul',
                            database='touristry')
cur=con.cursor()
#cur.execute("create database touristry")
cur.execute("create table place(destination varchar(50))")
con.commit()
con.close()
print("table created")
