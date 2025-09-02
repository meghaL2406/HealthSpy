from tkinter import *
import mysql.connector
from tkinter import messagebox
#from PIL import ImageTk,Image

root=Tk()
root.geometry("1000x1000")
root.resizable(0,0)
root.configure(bg="lavender")
root.title("Diet by Urvashi Godhwani")
con=mysql.connector.connect(host='localhost',
                            user='root',
                            password='rahul',
                            database='nutrients')
cur=con.cursor()

def b():
     f=Frame(bg="lavender")
     f.place(x=0,y=0,width=1000,height=1000)
     vb=Label(f,text="SIGN UP",bg="black",fg="red",font=("",40))
     vb.place(x=0,y=0,height=80,width=1000)
     un1=Label(f,text="Enter Name:",font=("arial",15),bg="lavender")
     un1.place(x=0,y=100)
     e1=Entry(f,font=("arial",15))
     e1.place(x=150,y=100)

     un2=Label(f,text="Enter Email i'd:",font=("arial",15),bg="lavender")
     un2.place(x=0,y=150)
     e2=Entry(f,font=("arial",15))
     e2.place(x=150,y=150)

     un3=Label(f,text="Enter Age:",font=("arial",15),bg="lavender")
     un3.place(x=0,y=200)
     e3=Entry(f,font=("arial",15))
     e3.place(x=150,y=200)

     un4=Label(f,text="Enter Gender:",font=("arial",15),bg="lavender")
     un4.place(x=0,y=250)
     e4=Entry(f,font=("arial",15))
     e4.place(x=150,y=250)

     un5=Label(f,text="Enter Phone No.",font=("arial",15),bg="lavender")
     un5.place(x=0,y=300)
     e5=Entry(f,font=("arial",15))
     e5.place(x=150,y=300)

     un6=Label(f,text="Enter Password:",font=("arial",15),bg="lavender")
     un6.place(x=0,y=350)
     e6=Entry(f,show="*",font=("arial",15))
     e6.place(x=150,y=350)
     def second():
          f1=Frame(bg="lavender")
          f1.place(x=0,y=0,width=1000,height=1000)
         #vb=Label(f,text="SIGN UP",bg="black",fg="red",font=("",40))
         #vb.place(x=0,y=0,height=80,width=1000)
         ##############################################################
          def third():
               f2=Frame(bg="lavender")
               f2.place(x=0,y=0,width=1000,height=1000)
               ####################
               def weightloss():
                    f3=Frame(bg="lavender")
                    f3.place(x=0,y=0,width=1000,height=1000)
                    ###########
                    def wlday1():
                          f4=Frame(bg="lavender")
                          f4.place(x=0,y=0,width=1000,height=1000)
                          vb=Label(f4,text="DAY 1",bg="black",fg="red",font=("",40))
                          vb.place(x=0,y=20,height=80,width=1000)
                          cur.execute("select * from Ediet2 where category='weight loss' and Day=1 ")
                          h=cur.fetchall()
                          for m in h:
                              u3=Label(f4,text="6_00am:",bg="yellow",fg="black")
                              u3.place(x=200,y=100)
                              u4=Label(f4,text=m[2],bg="yellow",fg="black")
                              u4.place(x=300,y=100)

                              u5=Label(f4,text="7_00:",bg="yellow",fg="black")
                              u5.place(x=200,y=150)
                              u6=Label(f4,text=m[3],bg="yellow",fg="black")
                              u6.place(x=300,y=150)

                              u7=Label(f4,text="8_00am:",bg="yellow",fg="black")
                              u7.place(x=200,y=200)
                              u8=Label(f4,text=m[4],bg="yellow",fg="black")
                              u8.place(x=300,y=200)

                              u9=Label(f4,text="11_30am:",bg="yellow",fg="black")
                              u9.place(x=200,y=250)
                              u10=Label(f4,text=m[5],bg="yellow",fg="black")
                              u10.place(x=300,y=250)
                               
                              u11=Label(f4,text="2_00am:",bg="yellow",fg="black")
                              u11.place(x=200,y=300)
                              u12=Label(f4,text=m[10],bg="yellow",fg="black")
                              u12.place(x=300,y=300)

                              u13=Label(f4,text="5_00pm:",bg="yellow",fg="black")
                              u13.place(x=200,y=350)
                              u14=Label(f4,text=m[6],bg="yellow",fg="black")
                              u14.place(x=300,y=350)

                              u15=Label(f4,text="7_30:",bg="yellow",fg="black")
                              u15.place(x=200,y=400)
                              u16=Label(f4,text=m[7],bg="yellow",fg="black")
                              u16.place(x=300,y=400)

                              u17=Label(f4,text="8_30:",bg="yellow",fg="black")
                              u17.place(x=200,y=450)
                              u18=Label(f4,text=m[8],bg="yellow",fg="black")
                              u18.place(x=300,y=450)

                              
                              #bk=Button(f4,text="<--",fg="black",bg="yellow",command=z)
                              #bk.place(x=10,y=500,width=30,height=30)

                                   


                    b1=Button(f3,text=" DAY 1",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=wlday1)
                    b1.place(x=300,y=60,width=450,height=80)
                    b2=Button(f3,text=" DAY 2",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=weightloss)
                    b2.place(x=300,y=160,width=450,height=80)
                    b3=Button(f3,text=" DAY 3",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=weightloss)
                    b3.place(x=300,y=260,width=450,height=80)
                    b4=Button(f3,text=" DAY 4",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=weightloss)
                    b4.place(x=300,y=360,width=450,height=80)
                    b5=Button(f3,text=" DAY 5",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=weightloss)
                    b5.place(x=300,y=460,width=450,height=80)
                    b6=Button(f3,text=" DAY 6",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=weightloss)
                    b6.place(x=300,y=560,width=450,height=80)
                    
               b1=Button(f2,text=" WEIGHT LOSS",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=weightloss)
               b1.place(x=300,y=150,width=450,height=100)
               ####################################################################
               def weightgain():

                    b1=Button(f1,text=" DAY 1",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=weightloss)
                    b1.place(x=300,y=190,width=450,height=80)
                    b2=Button(f1,text=" DAY 2",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=weightloss)
                    b2.place(x=300,y=290,width=450,height=80)
                    b3=Button(f1,text=" DAY 3",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=weightloss)
                    b3.place(x=300,y=390,width=450,height=80)
                    b4=Button(f1,text=" DAY 4",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=weightloss)
                    b4.place(x=300,y=490,width=450,height=80)
                    b5=Button(f1,text=" DAY 5",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=weightloss)
                    b5.place(x=300,y=590,width=450,height=80)
                    b6=Button(f1,text=" DAY 6",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=weightloss)
                    b6.place(x=300,y=690,width=450,height=80)
               
               b2=Button(f2,text="WEIGHT GAIN",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=weightgain)
               b2.place(x=300,y=300,width=450,height=100)
               #######################################################################
               def immunityboosting():

                    b1=Button(f1,text=" DAY 1",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=weightloss)
                    b1.place(x=300,y=190,width=450,height=80)
                    b2=Button(f1,text=" DAY 2",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=weightloss)
                    b2.place(x=300,y=290,width=450,height=80)
                    b3=Button(f1,text=" DAY 3",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=weightloss)
                    b3.place(x=300,y=390,width=450,height=80)
                    b4=Button(f1,text=" DAY 4",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=weightloss)
                    b4.place(x=300,y=490,width=450,height=80)
                    b5=Button(f1,text=" DAY 5",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=weightloss)
                    b5.place(x=300,y=590,width=450,height=80)
                    b6=Button(f1,text=" DAY 6",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=weightloss)
                    b6.place(x=300,y=690,width=450,height=80)
               
               b3=Button(f2,text="IMMUNITY BOOSTING",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=immunityboosting)
               b3.place(x=300,y=450,width=450,height=100)
         
          
          b1=Button(f1,text="Diet plan",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=third)
          b1.place(x=300,y=190,width=450,height=100)
         ##################################################################################################
          def bmi():
            f44=Frame(bg="lavender")
            f44.place(x=0,y=0,width=1000,height=1000)
            #b33=Button(f44,text="<--",fg="black",bg="yellow",command=z)
            #b33.place(x=10,y=600,width=30,height=30)
            u3=Label(f44,text="BMI CALCULATOR",bg="black",fg="red",font=("",40))
            u3.place(x=0,y=20,height=80,width=1000)
            global a,b
            a=DoubleVar()
            b=DoubleVar()
            def aa():
                x=a.get()
                y=a.get()
                z=b.get()
                a.set(y/(z*z))
                y=a.get()
                a.set(x)
                def m():
                    u3=Label(f44,text='YOUR BMI IS:',fg="black",font=("arial",12))
                    u3.place(x=0,y=400,width=220,height=50)
                    u3=Label(f44,text=y,fg="black",font=("arial",12))
                    u3.place(x=220,y=400,width=250,height=50)
                    if(y<18.5):
                        u3=Label(f44,text='YOU ARE IN UNDERWEIGHT RANGE:',fg="black",font=("arial",12))
                        u3.place(x=0,y=500,width=300,height=50)
                    elif(y>18.5 and y<24.9):
                        u3=Label(f44,text='YOU ARE IN HEALTHY WEIGHT RANGE:',fg="black",font=("arial",12))
                        u3.place(x=0,y=500,width=300,height=50)
                    elif(y>24.9 and y<29.9):
                        u3=Label(f44,text='YOU ARE IN OVERWEIGHT WEIGHT RANGE:',fg="black",font=("arial",12))
                        u3.place(x=0,y=500,width=300,height=50)
                    elif(y>29.9):
                        u3=Label(f44,text='YOU ARE IN OBESE RANGE:',fg="black",font=("arial",12))
                        u3.place(x=0,y=500,width=300,height=50)
                    else:
                        u3=Label(f44,text='####',fg="black",font=("arial",12))
                        u3.place(x=0,y=500,width=300,height=50)
                        
                m()
                
            u3=Label(f44,text="Weight(kg):",fg="black",font=("arial",12))
            u3.place(x=0,y=100,width=90,height=50)
            e1=Entry(f44,font=("arial",12),textvariable=a,fg="black")
            e1.place(x=90,y=100,width=50,height=50)
            u33=Label(f44,text="Height(m):",fg="black",font=("arial",12))
            u33.place(x=0,y=200,width=90,height=50)
            e11=Entry(f44,font=("arial",12),textvariable=b,fg="black")
            e11.place(x=90,y=200,width=50,height=50)
            b1=Button(f44,text="click",command=aa)
            b1.place(x=0,y=300,width=50,height=50)





          b2=Button(f1,text="BMI calculator",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=bmi)
          b2.place(x=300,y=290,width=450,height=100)
          #########################################################################
          def water():
            f33=Frame(bg="lavender")
            f33.place(x=0,y=0,width=1000,height=1000)
            #b33=Button(f33,text="<--",fg="black",bg="yellow",command=z)
            #b33.place(x=10,y=500,width=30,height=30)

            u3=Label(f33,text="WATER INTAKE CALCULATOR",bg="black",fg="red",font=("",40))
            u3.place(x=0,y=20,height=80,width=1000)
            global a
            a=DoubleVar()
            def k():
                y=a.get()
                m=a.get()
                a.set(y/30)
                y=a.get()
                a.set(m)
                def m():
                    u3=Label(f33,text='Consume water (litres per day):',fg="black",font=("arial",12))
                    u3.place(x=0,y=300,width=220,height=50)
                    u3=Label(f33,text=y,fg="black",font=("arial",12))
                    u3.place(x=220,y=300,width=250,height=50)
                
                m()


            u3=Label(f33,text="Weight(kg):",fg="black",font=("arial",12))
            u3.place(x=0,y=100,width=90,height=50)
            e1=Entry(f33,font=("arial",12),textvariable=a,fg="black")
            e1.place(x=90,y=100,width=50,height=50)
            b1=Button(f33,text="click",command=k)
            b1.place(x=0,y=200,width=50,height=50)

          b3=Button(f1,text="Water Intake calculator",font=("Fruits",30),bg="magenta",fg="white",
                       activebackground="white",activeforeground="black",command=water)
          b3.place(x=300,y=390,width=450,height=100)

         #########################################################################

     b1=Button(root,text="sign up",bg="white",fg="black",font=("arial",15),command=second)
     b1.place(x=100,y=500)
b()
root.mainloop()


