import mysql.connector
con=mysql.connector.connect(host='localhost',
                            user='root',
                            password='megha',
                            database='nutrients')
cur=con.cursor()

ch='y'
while(ch=='y'):
    typee=input("enter type:")
    part=input("enter part:")
    nameofood=input("enter name of food:")
    energy=input("enter energy present in food:")
    carbs=input("enter carbs:")
    fat=input("enter fat:")
    fibre=input("enter fibre:")
    protein=input("enter protein:")
    calcium=input("enter calcium:")
    iron=input("enter iron:")
    magnesium=input("enter magnesium:")
    zinc=input("enter zinc:")
    q="insert into foodss values('{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}')".format(typee,part,nameofood,energy,carbs,fat,fibre,protein,calcium,iron,magnesium,zinc)
    cur.execute(q)
    
    ch=input("want to add more (y/n)")
    con.commit()
    con.close()
