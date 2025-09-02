from tkinter import *
import mysql.connector
root=Tk()
root.geometry("1000x1000")
root.resizable(0,0)
root.configure(bg="lavender")
root.title("Megha Lalwani")
con=mysql.connector.connect(host='localhost',
                            user='root',
                            password='rahul',
                            database='career')
cur=con.cursor()

global a
def feedback():
     f=Frame(bg="lightblue")
     f.place(x=0,y=0,width=1000,height=1000)
                         
     u1=Label(f,text="FEEDBACK",bg="black",fg="red",font=("",40))
     u1.place(x=0,y=20,height=80,width=1000)
     def k():
          f2=Frame(bg="lightblue")
          f2.place(x=0,y=0,width=1000,height=1000)

          global a
          
          a=StringVar()
          e1=Entry(f2,font=("arial",12),textvariable=a,fg="black")
          e1.place(x=90,y=100,width=500,height=50)
          
          
          
          def m():
               u3=Label(f2,text="submiited",bg="black",fg="red",font=("",20))
               u3.place(x=90,y=300,height=40,width=300)
               y=a.get()
               
               q="insert into feedback values('{}')".format(y)
               cur.execute(q)
          b2=Button(f2,text="submit",command=m)
          b2.place(x=90,y=200,width=250,height=50)
          b3=Button(f2,text="<--",fg="black",bg="yellow",command=feedback)
          b3.place(x=10,y=500,width=30,height=30)
             
     b1=Button(f,text="add your feedback",command=k)
     b1.place(x=0,y=200,width=250,height=50)
     def b():
          f3=Frame(bg="lightblue")
          f3.place(x=0,y=0,width=1000,height=1000)



          cur.execute("select * from feedback")
          h=cur.fetchall()
          xx=0
          yy=10
          
          for i in h:
               
               u2=Label(f3,text=i,bg="white",fg="black",font=("",20))
               u2.place(x=xx,y=yy,height=30,width=1000)
               yy=yy+35

               b3=Button(f3,text="<--",fg="black",bg="yellow",command=feedback)
               b3.place(x=10,y=500,width=30,height=30)
          
     b2=Button(f,text="view others feedback",command=b)
     b2.place(x=400,y=200,width=250,height=50)



feedback()
root.mainloop()
con.commit()
con.close()




