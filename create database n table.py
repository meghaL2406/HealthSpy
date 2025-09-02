import mysql.connector
con=mysql.connector.connect(host='localhost',
                            user='root',
                            password='rahul',
                            database='nutrients')
cur=con.cursor()
#cur.execute("create database nutrients")
cur.execute("create table foods(type varchar(100),nameofood varchar(50),energy varchar(20),carbs varchar(20),fat varchar(50),fibre varchar(50),protein varchar(50),calcium varchar(50),iron varchar(50),magnesium varchar(50),zinc varchar(50))")
con.commit()
con.close()
print("table created")
