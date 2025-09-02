import mysql.connector
con=mysql.connector.connect(host='localhost',
                            user='root',
                            password='rahul',
                            database='nutrients')
cur=con.cursor()



q="insert into foods values('food that heal your body','Carrot','22.2','0','5.8','0.6','1.2','1.7','20.1','12.1','0.1')"
cur.execute(q)
q1="insert into foods values('food that heal your body','Bell pepper','20','7.77','1.7','0.86','4.64','16','0.6','4.3','0.034')"
cur.execute(q1)
'''q2="insert into foods values('immunity boosting foods','Almond','164','6.2','13.7','3.4','5.9','70.3','1','71.4','0.8')"
cur.execute(q2)
q3="insert into foods values('immunity boosting foods','Walnut','193.3','3.8','18.3','1.9','4.3','27.4','0.8','44.2','0.9')"
cur.execute(q3)
q4="insert into foods values('immunity boosting foods','Lemon','14.5','4.5','0.1','3','0.4','37.5','0.2','4.2','0.1')"
cur.execute(q4)
q5="insert into foods values('immunity boosting foods','Blueberries','57','14.49','0.33','2.4','0.74','6','0.28','6','0.165')"
cur.execute(q5)
q6="insert into foods values('immunity boosting foods','Greentea','4','-','-','-','-','-','0.2','1','-')"
cur.execute(q6)

   
q7="insert into foods values('world best food','Brocolli','27.5','-','0.3','2.6','1.9','32.2','1.5','16.4','0.4')"
cur.execute(q7)
q8="insert into foods values('world best food','Kale','49','8.8','0.9','3.6','4.3','150','1.5','47','0.6')"
cur.execute(q8)
q9="insert into foods values('world best food','Spinach','14.4','2.5','0.2','1.8','1.6','142','0.7','6.3','0.1')"
cur.execute(q9)
q10="insert into foods values('world best food','Pumpkin seeds','160.6','5','12.8','1.1','6.9','12','4.2','150','2.1')"
cur.execute(q10)
q11="insert into foods values('world best food','Tomatillo','10.9','7.2','2.9','0.6','0.3','2.4','-','13.3','-')"
cur.execute(q11)
q12="insert into foods values('world best food','Raspberry','28.1','7.3','0.4','4','0.4','15.4','0.4','13.5','0.2')"
cur.execute(q12)
q13="insert into foods values('Herbal Tea','Chamomile','1','0.2','-','40.3','-','2','0.08','1','0.04')"
cur.execute(q13)
q14="insert into foods values('Herbal Tea','Lemonbalm','1','0.2','-','-','-','2','0.8','1','0.04')"
cur.execute(q14)'''
con.commit()
con.close()
