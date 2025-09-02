from tkinter import *
import webbrowser 
import mysql.connector
from tkinter import messagebox
from PIL import ImageTk,Image
from tkinter import PhotoImage
root=Tk()
root.geometry("1000x1000")
root.resizable(0,0)
img=ImageTk.PhotoImage(Image.open("fitgym.jpg"))
opi=ImageTk.PhotoImage(Image.open("yoga.jpg"))
gy=ImageTk.PhotoImage(Image.open("gy.jpg"))
men=ImageTk.PhotoImage(Image.open("mens.jpg"))
bi=ImageTk.PhotoImage(Image.open("back.jpg"))


root.title("FITNESS AND NUTRIENTS BY RAHUL LALWANI")
con=mysql.connector.connect(host='localhost',
                            user='root',
                            password='rahul',
                            database='nutrients')
cur=con.cursor()
root.config(bg="dark grey")
def b():
    f=Frame(bg="grey")
    f.place(x=0,y=0,width=1000,height=1000)
   
    bg_img=Label(f,bg="medium purple")
    bg_img.place(relheight=1,relwidth=1)
    vb=Label(f,text="SIGN UP",bg="black",fg="red",font=("",40))
    vb.place(x=0,y=0,height=80,width=1000)
    un1=Label(f,text="Enter Name:",font=("arial",15),bg="medium purple")
    un1.place(x=0,y=100)
    e1=Entry(f,font=("arial",15))
    e1.place(x=150,y=100)

    un2=Label(f,text="Enter Email i'd:",font=("arial",15),bg="medium purple")
    un2.place(x=0,y=150)
    e2=Entry(f,font=("arial",15))
    e2.place(x=150,y=150)

    un3=Label(f,text="Enter Age:",font=("arial",15),bg="medium purple")
    un3.place(x=0,y=200)
    e3=Entry(f,font=("arial",15))
    e3.place(x=150,y=200)

    un4=Label(f,text="Enter Gender:",font=("arial",15),bg="medium purple")
    un4.place(x=0,y=250)
    e4=Entry(f,font=("arial",15))
    e4.place(x=150,y=250)

    un5=Label(f,text="Enter Phone No.",font=("arial",15),bg="medium purple")
    un5.place(x=0,y=300)
    e5=Entry(f,font=("arial",15))
    e5.place(x=150,y=300)

    un6=Label(f,text="Enter Password:",font=("arial",15),bg="medium purple")
    un6.place(x=0,y=350)
    e6=Entry(f,show="*",font=("arial",15))
    e6.place(x=150,y=350)
    b1=Button(root,text="Sign Up",bg="white",fg="black",font=("arial",15),activebackground="black",activeforeground="yellow",command=option)
    b1.place(x=100,y=500)
    b16=Button(text="BACK<--",bg="black",fg="white",font=30,activebackground="yellow",activeforeground="black",command=homepage)
    b16.place(x=0,y=600,width=80,height=20)

def z():
        
        f1=Frame(bg="lightblue")
        f1.place(x=0,y=0,width=1000,height=1000)
        b1=Button(f1,text="<--",fg="black",bg="yellow",command=option)
        b1.place(x=10,y=500,width=30,height=30)
        
        def m():
            f2=Frame(bg="lightblue")
            f2.place(x=0,y=0,width=1000,height=1000)
            b2=Button(f2,text="<--",fg="black",bg="yellow",command=z)
            b2.place(x=10,y=500,width=30,height=30)
            '''global f3
            f3=Frame(bg="lightblue")
            f3.place(x=0,y=0,width=1000,height=1000)'''
                     

            def orange():
             #global f3
                f3=Frame(bg="lightblue")
                f3.place(x=0,y=0,width=1000,height=1000)
                 

                vb=Label(f3,text="ORANGE",bg="black",fg="red",font=("",40))
                vb.place(x=0,y=20,height=80,width=1000)
                 
                cur.execute("select * from foods where type='immunity boosting foods' and nameofood='orange'")
                h=cur.fetchall()
                 
                for m in h:
                    u3=Label(f3,text="Energy(in kcal):",bg="lightblue",fg="black",font=("",15))
                    u3.place(x=200,y=100)
                    u4=Label(f3,text=m[2],bg="lightblue",fg="black",font=("",15))
                    u4.place(x=350,y=100)

                    u5=Label(f3,text="Carbs(in g):",bg="lightblue",fg="black",font=("",15))
                    u5.place(x=200,y=150)
                    u6=Label(f3,text=m[3],bg="lightblue",fg="black",font=("",15))
                    u6.place(x=350,y=150)

                    u7=Label(f3,text="Fat(in g):",bg="lightblue",fg="black",font=("",15))
                    u7.place(x=200,y=200)
                    u8=Label(f3,text=m[4],bg="lightblue",fg="black",font=("",15))
                    u8.place(x=350,y=200)

                    u9=Label(f3,text="Fibre(in g):",bg="lightblue",fg="black",font=("",15))
                    u9.place(x=200,y=250)
                    u10=Label(f3,text=m[5],bg="lightblue",fg="black",font=("",15))
                    u10.place(x=350,y=250)
                     
                    u11=Label(f3,text="Protein(in g):",bg="lightblue",fg="black",font=("",15))
                    u11.place(x=200,y=300)
                    u12=Label(f3,text=m[6],bg="lightblue",fg="black",font=("",15))
                    u12.place(x=350,y=300)

                    u13=Label(f3,text="Calcium(in mg):",bg="lightblue",fg="black",font=("",15))
                    u13.place(x=200,y=350)
                    u14=Label(f3,text=m[7],bg="lightblue",fg="black",font=("",15))
                    u14.place(x=350,y=350)

                    u15=Label(f3,text="Iron(in g):",bg="lightblue",fg="black",font=("",15))
                    u15.place(x=200,y=400)
                    u16=Label(f3,text=m[8],bg="lightblue",fg="black",font=("",15))
                    u16.place(x=350,y=400)

                    u17=Label(f3,text="Magnesium(in g):",bg="lightblue",fg="black",font=("",15))
                    u17.place(x=200,y=450)
                    u18=Label(f3,text=m[9],bg="lightblue",fg="black",font=("",15))
                    u18.place(x=355,y=450)

                    u19=Label(f3,text="Zinc(in g):",bg="lightblue",fg="black",font=("",15))
                    u19.place(x=200,y=500)
                    u20=Label(f3,text=m[10],bg="lightblue",fg="black",font=("",15))
                    u20.place(x=350,y=500)
                bk=Button(f3,text="<--",fg="black",bg="yellow",command=z)
                bk.place(x=10,y=500,width=30,height=30)
            b1=Button(f2,text="Orange",font=("",30),bg="blue",fg="white",
                  activebackground="white",activeforeground="black",command=orange)
            b1.place(x=25,y=30,width=450,height=100)
            


            def ginger():
                f4=Frame(bg="lightblue")
                f4.place(x=0,y=0,width=1000,height=1000)
                vb=Label(f4,text="GINGER",bg="black",fg="red",font=("",40))
                vb.place(x=0,y=20,height=80,width=1000)
                #root.iconbitmap('C:\\Users\\abcd\\Desktop\\project megha')
                #myim = ImageTk.PhotoImage(Image.open("ginger.jpeg"))
                #my_label = Label(f4,image=myim)
                #Smy_label.place(x=600,y=100,width=300,height=300)
                #myim.show()
                '''b1=Button(f4,text="<--",font=("",15),bg="blue",fg="white",command=m)
                b1.place(x=10,y=10)'''
                cur.execute("select * from foods where type='immunity boosting foods' and nameofood='ginger'")
                h=cur.fetchall()
                for m in h:
                    u3=Label(f4,text="Energy:",bg="lightblue",fg="black")
                    u3.place(x=200,y=100)
                    u4=Label(f4,text=m[2],bg="yellow",fg="black")
                    u4.place(x=300,y=100)

                    u5=Label(f4,text="Carbs:",bg="yellow",fg="black")
                    u5.place(x=200,y=150)
                    u6=Label(f4,text=m[3],bg="yellow",fg="black")
                    u6.place(x=300,y=150)

                    u7=Label(f4,text="Fat:",bg="yellow",fg="black")
                    u7.place(x=200,y=200)
                    u8=Label(f4,text=m[4],bg="yellow",fg="black")
                    u8.place(x=300,y=200)

                    u9=Label(f4,text="Fibre:",bg="yellow",fg="black")
                    u9.place(x=200,y=250)
                    u10=Label(f4,text=m[5],bg="yellow",fg="black")
                    u10.place(x=300,y=250)
                     
                    u11=Label(f4,text="Protein:",bg="yellow",fg="black")
                    u11.place(x=200,y=300)
                    u12=Label(f4,text=m[6],bg="yellow",fg="black")
                    u12.place(x=300,y=300)

                    u13=Label(f4,text="Calcium:",bg="yellow",fg="black")
                    u13.place(x=200,y=350)
                    u14=Label(f4,text=m[7],bg="yellow",fg="black")
                    u14.place(x=300,y=350)

                    u15=Label(f4,text="Iron:",bg="yellow",fg="black")
                    u15.place(x=200,y=400)
                    u16=Label(f4,text=m[8],bg="yellow",fg="black")
                    u16.place(x=300,y=400)

                    u17=Label(f4,text="Magnesium:",bg="yellow",fg="black")
                    u17.place(x=200,y=450)
                    u18=Label(f4,text=m[9],bg="yellow",fg="black")
                    u18.place(x=300,y=450)

                    u19=Label(f4,text="Zinc:",bg="yellow",fg="black")
                    u19.place(x=200,y=500)
                    u20=Label(f4,text=m[10],bg="yellow",fg="black")
                    u20.place(x=300,y=500)
                bk=Button(f4,text="<--",fg="black",bg="yellow",command=z)
                bk.place(x=10,y=500,width=30,height=30)
            b2=Button(f2,text="Ginger",font=("",30),bg="red",fg="white",
                  activebackground="white",activeforeground="black",command=ginger)
            b2.place(x=500,y=30,width=450,height=100)
            def almond():
                f5=Frame(bg="lightblue")
                f5.place(x=0,y=0,width=1000,height=1000)
                vb=Label(f5,text="ALMOND",bg="black",fg="red",font=("",40))
                vb.place(x=0,y=20,height=80,width=1000)
                '''b1=Button(f5,text="<--",font=("",15),bg="blue",fg="white",command=m)
                b1.place(x=10,y=10)'''
                cur.execute("select * from foods where type='immunity boosting foods' and nameofood='almond'")
                h=cur.fetchall()
                for m in h:
                    u3=Label(f5,text="Energy:",bg="yellow",fg="black")
                    u3.place(x=200,y=100)
                    u4=Label(f5,text=m[2],bg="yellow",fg="black")
                    u4.place(x=300,y=100)

                    u5=Label(f5,text="Carbs:",bg="yellow",fg="black")
                    u5.place(x=200,y=150)
                    u6=Label(f5,text=m[3],bg="yellow",fg="black")
                    u6.place(x=300,y=150)

                    u7=Label(f5,text="Fat:",bg="yellow",fg="black")
                    u7.place(x=200,y=200)
                    u8=Label(f5,text=m[4],bg="yellow",fg="black")
                    u8.place(x=300,y=200)

                    u9=Label(f5,text="Fibre:",bg="yellow",fg="black")
                    u9.place(x=200,y=250)
                    u10=Label(f5,text=m[5],bg="yellow",fg="black")
                    u10.place(x=300,y=250)
                     
                    u11=Label(f5,text="Protein:",bg="yellow",fg="black")
                    u11.place(x=200,y=300)
                    u12=Label(f5,text=m[6],bg="yellow",fg="black")
                    u12.place(x=300,y=300)

                    u13=Label(f5,text="Calcium:",bg="yellow",fg="black")
                    u13.place(x=200,y=350)
                    u14=Label(f5,text=m[7],bg="yellow",fg="black")
                    u14.place(x=300,y=350)

                    u15=Label(f5,text="Iron:",bg="yellow",fg="black")
                    u15.place(x=200,y=400)
                    u16=Label(f5,text=m[8],bg="yellow",fg="black")
                    u16.place(x=300,y=400)

                    u17=Label(f5,text="Magnesium:",bg="yellow",fg="black")
                    u17.place(x=200,y=450)
                    u18=Label(f5,text=m[9],bg="yellow",fg="black")
                    u18.place(x=300,y=450)

                    u19=Label(f5,text="Zinc:",bg="yellow",fg="black")
                    u19.place(x=200,y=500)
                    u20=Label(f5,text=m[10],bg="yellow",fg="black")
                    u20.place(x=300,y=500)
                bk=Button(f5,text="<--",fg="black",bg="yellow",command=z)
                bk.place(x=10,y=500,width=30,height=30)
            b3=Button(f2,text="Almond",font=("",30),bg="green",fg="white",
                  activebackground="white",activeforeground="black",command=almond)
            b3.place(x=25,y=150,width=450,height=100)
            def walnut():
                f6=Frame(bg="lightblue")
                f6.place(x=0,y=0,width=1000,height=1000)
                vb=Label(f6,text="WALNUT",bg="black",fg="red",font=("",40))
                vb.place(x=0,y=20,height=80,width=1000)
                '''b1=Button(f4,text="<--",font=("",15),bg="blue",fg="white",command=m)
                b1.place(x=10,y=10)'''
                cur.execute("select * from foods where type='immunity boosting foods' and nameofood='walnut'")
                h=cur.fetchall()
                for m in h:
                    u3=Label(f6,text="Energy:",bg="yellow",fg="black")
                    u3.place(x=200,y=100)
                    u4=Label(f6,text=m[2],bg="yellow",fg="black")
                    u4.place(x=300,y=100)

                    u5=Label(f6,text="Carbs:",bg="yellow",fg="black")
                    u5.place(x=200,y=150)
                    u6=Label(f6,text=m[3],bg="yellow",fg="black")
                    u6.place(x=300,y=150)

                    u7=Label(f6,text="Fat:",bg="yellow",fg="black")
                    u7.place(x=200,y=200)
                    u8=Label(f6,text=m[4],bg="yellow",fg="black")
                    u8.place(x=300,y=200)

                    u9=Label(f6,text="Fibre:",bg="yellow",fg="black")
                    u9.place(x=200,y=250)
                    u10=Label(f6,text=m[5],bg="yellow",fg="black")
                    u10.place(x=300,y=250)
                     
                    u11=Label(f6,text="Protein:",bg="yellow",fg="black")
                    u11.place(x=200,y=300)
                    u12=Label(f6,text=m[6],bg="yellow",fg="black")
                    u12.place(x=300,y=300)

                    u13=Label(f6,text="Calcium:",bg="yellow",fg="black")
                    u13.place(x=200,y=350)
                    u14=Label(f6,text=m[7],bg="yellow",fg="black")
                    u14.place(x=300,y=350)

                    u15=Label(f6,text="Iron:",bg="yellow",fg="black")
                    u15.place(x=200,y=400)
                    u16=Label(f6,text=m[8],bg="yellow",fg="black")
                    u16.place(x=300,y=400)

                    u17=Label(f6,text="Magnesium:",bg="yellow",fg="black")
                    u17.place(x=200,y=450)
                    u18=Label(f6,text=m[9],bg="yellow",fg="black")
                    u18.place(x=300,y=450)

                    u19=Label(f6,text="Zinc:",bg="yellow",fg="black")
                    u19.place(x=200,y=500)
                    u20=Label(f6,text=m[10],bg="yellow",fg="black")
                    u20.place(x=300,y=500)
                bk=Button(f6,text="<--",fg="black",bg="yellow",command=z)
                bk.place(x=10,y=500,width=30,height=30)
            b4=Button(f2,text="Walnut",font=("",30),bg="orange",fg="white",
                  activebackground="white",activeforeground="black",command=walnut)
            b4.place(x=500,y=150,width=450,height=100)
            def lemon():
                f7=Frame(bg="lightblue")
                f7.place(x=0,y=0,width=1000,height=1000)
                vb=Label(F7,text="LEMON",bg="black",fg="red",font=("",40))
                vb.place(x=0,y=20,height=80,width=1000)
                '''b1=Button(f4,text="<--",font=("",15),bg="blue",fg="white",command=m)
                b1.place(x=10,y=10)'''
                cur.execute("select * from foods where type='immunity boosting foods' and nameofood='lemon'")
                h=cur.fetchall()
                for m in h:
                    u3=Label(f7,text="Energy:",bg="yellow",fg="black")
                    u3.place(x=200,y=100)
                    u4=Label(f7,text=m[2],bg="yellow",fg="black")
                    u4.place(x=300,y=100)

                    u5=Label(f7,text="Carbs:",bg="yellow",fg="black")
                    u5.place(x=200,y=150)
                    u6=Label(f7,text=m[3],bg="yellow",fg="black")
                    u6.place(x=300,y=150)

                    u7=Label(f7,text="Fat:",bg="yellow",fg="black")
                    u7.place(x=200,y=200)
                    u8=Label(f7,text=m[4],bg="yellow",fg="black")
                    u8.place(x=300,y=200)

                    u9=Label(f7,text="Fibre:",bg="yellow",fg="black")
                    u9.place(x=200,y=250)
                    u10=Label(f7,text=m[5],bg="yellow",fg="black")
                    u10.place(x=300,y=250)
                     
                    u11=Label(f7,text="Protein:",bg="yellow",fg="black")
                    u11.place(x=200,y=300)
                    u12=Label(f7,text=m[6],bg="yellow",fg="black")
                    u12.place(x=300,y=300)

                    u13=Label(f7,text="Calcium:",bg="yellow",fg="black")
                    u13.place(x=200,y=350)
                    u14=Label(f7,text=m[7],bg="yellow",fg="black")
                    u14.place(x=300,y=350)

                    u15=Label(f7,text="Iron:",bg="yellow",fg="black")
                    u15.place(x=200,y=400)
                    u16=Label(f7,text=m[8],bg="yellow",fg="black")
                    u16.place(x=300,y=400)

                    u17=Label(f7,text="Magnesium:",bg="yellow",fg="black")
                    u17.place(x=200,y=450)
                    u18=Label(f7,text=m[9],bg="yellow",fg="black")
                    u18.place(x=300,y=450)

                    u19=Label(f7,text="Zinc:",bg="yellow",fg="black")
                    u19.place(x=200,y=500)
                    u20=Label(f7,text=m[10],bg="yellow",fg="black")
                    u20.place(x=300,y=500)
                bk=Button(f7,text="<--",fg="black",bg="yellow",command=z)
                bk.place(x=10,y=500,width=30,height=30)
            b5=Button(f2,text="Lemon",font=("",30),bg="purple",fg="white",
                  activebackground="white",activeforeground="black",command=lemon)
            b5.place(x=25,y=270,width=450,height=100)
            def blueberries():
                f8=Frame(bg="lightblue")
                f8.place(x=0,y=0,width=1000,height=1000)
                vb=Label(f8,text="BLUEBERRIES",bg="black",fg="red",font=("",40))
                vb.place(x=0,y=20,height=80,width=1000)
                '''b1=Button(f4,text="<--",font=("",15),bg="blue",fg="white",command=m)
                b1.place(x=10,y=10)'''
                cur.execute("select * from foods where type='immunity boosting foods' and nameofood='Blueberries'")
                h=cur.fetchall()
                for m in h:
                    u3=Label(f8,text="Energy:",bg="yellow",fg="black")
                    u3.place(x=200,y=100)
                    u4=Label(f8,text=m[2],bg="yellow",fg="black")
                    u4.place(x=300,y=100)

                    u5=Label(f8,text="Carbs:",bg="yellow",fg="black")
                    u5.place(x=200,y=150)
                    u6=Label(f8,text=m[3],bg="yellow",fg="black")
                    u6.place(x=300,y=150)

                    u7=Label(f8,text="Fat:",bg="yellow",fg="black")
                    u7.place(x=200,y=200)
                    u8=Label(f8,text=m[4],bg="yellow",fg="black")
                    u8.place(x=300,y=200)

                    u9=Label(f8,text="Fibre:",bg="yellow",fg="black")
                    u9.place(x=200,y=250)
                    u10=Label(f8,text=m[5],bg="yellow",fg="black")
                    u10.place(x=300,y=250)
                     
                    u11=Label(f8,text="Protein:",bg="yellow",fg="black")
                    u11.place(x=200,y=300)
                    u12=Label(f8,text=m[6],bg="yellow",fg="black")
                    u12.place(x=300,y=300)

                    u13=Label(f8,text="Calcium:",bg="yellow",fg="black")
                    u13.place(x=200,y=350)
                    u14=Label(f8,text=m[7],bg="yellow",fg="black")
                    u14.place(x=300,y=350)

                    u15=Label(f8,text="Iron:",bg="yellow",fg="black")
                    u15.place(x=200,y=400)
                    u16=Label(f8,text=m[8],bg="yellow",fg="black")
                    u16.place(x=300,y=400)

                    u17=Label(f8,text="Magnesium:",bg="yellow",fg="black")
                    u17.place(x=200,y=450)
                    u18=Label(f8,text=m[9],bg="yellow",fg="black")
                    u18.place(x=300,y=450)

                    u19=Label(f8,text="Zinc:",bg="yellow",fg="black")
                    u19.place(x=200,y=500)
                    u20=Label(f8,text=m[10],bg="yellow",fg="black")
                    u20.place(x=300,y=500)
                bk=Button(f8,text="<--",fg="black",bg="yellow",command=z)
                bk.place(x=10,y=500,width=30,height=30)
            b6=Button(f2,text="Blueberries",font=("Fruits",30),bg="magenta",fg="white",
                  activebackground="white",activeforeground="black",command=blueberries)
            b6.place(x=500,y=270,width=450,height=100)
            def greentea():
                f88=Frame(bg="lightblue")
                f88.place(x=0,y=0,width=1000,height=1000)
                vb=Label(f88,text="GREEN TEA",bg="black",fg="red",font=("",40))
                vb.place(x=0,y=20,height=80,width=1000)
                '''b1=Button(f4,text="<--",font=("",15),bg="blue",fg="white",command=m)
                b1.place(x=10,y=10)'''
                cur.execute("select * from foods where type='immunity boosting foods' and nameofood='Green tea'")
                h=cur.fetchall()
                for m in h:
                    u3=Label(f88,text="Energy:",bg="yellow",fg="black")
                    u3.place(x=200,y=100)
                    u4=Label(f88,text=m[2],bg="yellow",fg="black")
                    u4.place(x=300,y=100)

                    u5=Label(f88,text="Carbs:",bg="yellow",fg="black")
                    u5.place(x=200,y=150)
                    u6=Label(f88,text=m[3],bg="yellow",fg="black")
                    u6.place(x=300,y=150)

                    u7=Label(f88,text="Fat:",bg="yellow",fg="black")
                    u7.place(x=200,y=200)
                    u8=Label(f88,text=m[4],bg="yellow",fg="black")
                    u8.place(x=300,y=200)

                    u9=Label(f88,text="Fibre:",bg="yellow",fg="black")
                    u9.place(x=200,y=250)
                    u10=Label(f88,text=m[5],bg="yellow",fg="black")
                    u10.place(x=300,y=250)
                     
                    u11=Label(f88,text="Protein:",bg="yellow",fg="black")
                    u11.place(x=200,y=300)
                    u12=Label(f88,text=m[6],bg="yellow",fg="black")
                    u12.place(x=300,y=300)

                    u13=Label(f88,text="Calcium:",bg="yellow",fg="black")
                    u13.place(x=200,y=350)
                    u14=Label(f88,text=m[7],bg="yellow",fg="black")
                    u14.place(x=300,y=350)

                    u15=Label(f88,text="Iron:",bg="yellow",fg="black")
                    u15.place(x=200,y=400)
                    u16=Label(f88,text=m[8],bg="yellow",fg="black")
                    u16.place(x=300,y=400)

                    u17=Label(f88,text="Magnesium:",bg="yellow",fg="black")
                    u17.place(x=200,y=450)
                    u18=Label(f88,text=m[9],bg="yellow",fg="black")
                    u18.place(x=300,y=450)

                    u19=Label(f88,text="Zinc:",bg="yellow",fg="black")
                    u19.place(x=200,y=500)
                    u20=Label(f88,text=m[10],bg="yellow",fg="black")
                    u20.place(x=300,y=500)
                bk=Button(f88,text="<--",fg="black",bg="yellow",command=z)
                bk.place(x=10,y=500,width=30,height=30)
            b7=Button(f2,text="Greentea",font=("",30),bg="brown",fg="white",
                  activebackground="white",activeforeground="black",command=greentea)
            b7.place(x=260,y=390,width=450,height=100)
            
        b1=Button(f1,text="Immunity boosting foods",font=("",30),bg="blue",fg="white",
                  activebackground="white",activeforeground="black",command=m)
        b1.place(x=25,y=30,width=450,height=100)
        
        def n():
            f9=Frame(bg="lightblue")
            f9.place(x=0,y=0,width=1000,height=1000)
            b9=Button(f9,text="<--",fg="black",bg="yellow",command=z)
            b9.place(x=10,y=500,width=30,height=30)

            def brocolli():
                f10=Frame(bg="lightblue")
                f10.place(x=0,y=0,width=1000,height=1000)
                vb=Label(f10,text="BROCOLLI",bg="black",fg="red",font=("",40))
                vb.place(x=0,y=20,height=80,width=1000)
                #b1=Button(f4,text="<--",font=("",15),bg="blue",fg="white",command=m)
                #b1.place(x=10,y=10)
                cur.execute("select * from foods where type='world best food' and nameofood='Brocolli'")
                h=cur.fetchall()
                for m in h:
                    u3=Label(f10,text="Energy(in kcal):",bg="lightblue",font=("",15),fg="black")
                    u3.place(x=200,y=100)
                    u4=Label(f10,text=m[2],bg="lightblue",font=("",15),fg="black")
                    u4.place(x=350,y=100)

                    u5=Label(f10,text="Carbs(in g):",bg="lightblue",font=("",15),fg="black")
                    u5.place(x=200,y=150)
                    u6=Label(f10,text=m[3],bg="lightblue",font=("",15),fg="black")
                    u6.place(x=350,y=150)

                    u7=Label(f10,text="Fat(in g):",bg="lightblue",font=("",15),fg="black")
                    u7.place(x=200,y=200)
                    u8=Label(f10,text=m[4],bg="lightblue",font=("",15),fg="black")
                    u8.place(x=350,y=200)

                    u9=Label(f10,text="Fibre(in g):",bg="lightblue",font=("",15),fg="black")
                    u9.place(x=200,y=250)
                    u10=Label(f10,text=m[5],bg="lightblue",font=("",15),fg="black")
                    u10.place(x=350,y=250)
                     
                    u11=Label(f10,text="Protein(in g):",bg="lightblue",font=("",15),fg="black")
                    u11.place(x=200,y=300)
                    u12=Label(f10,text=m[6],bg="lightblue",font=("",15),fg="black")
                    u12.place(x=350,y=300)

                    u13=Label(f10,text="Calcium(in mg):",bg="lightblue",font=("",15),fg="black")
                    u13.place(x=200,y=350)
                    u14=Label(f10,text=m[7],bg="lightblue",font=("",15),fg="black")
                    u14.place(x=350,y=350)

                    u15=Label(f10,text="Iron(in mg):",bg="lightblue",font=("",15),fg="black")
                    u15.place(x=200,y=400)
                    u16=Label(f10,text=m[8],bg="lightblue",font=("",15),fg="black")
                    u16.place(x=350,y=400)

                    u17=Label(f10,text="Magnesium(in mg):",font=("",15),bg="lightblue",fg="black")
                    u17.place(x=200,y=450)
                    u18=Label(f10,text=m[9],bg="lightblue",font=("",15),fg="black")
                    u18.place(x=355,y=450)

                    u19=Label(f10,text="Zinc(in mg):",bg="lightblue",font=("",15),fg="black")
                    u19.place(x=200,y=500)
                    u20=Label(f10,text=m[10],bg="lightblue",font=("",15),fg="black")
                    u20.place(x=350,y=500)
                bk=Button(f10,text="<--",fg="black",bg="yellow",command=z)
                bk.place(x=10,y=500,width=30,height=30)
            b1=Button(f9,text="Brocolli",font=("",30),bg="Orange",fg="white",
                  activebackground="white",activeforeground="black",command=brocolli)
            b1.place(x=25,y=30,width=450,height=100)
            def kale():
                f11=Frame(bg="lightblue")
                f11.place(x=0,y=0,width=1000,height=1000)
                vb=Label(f11,text="KALE",bg="black",fg="red",font=("",40))
                vb.place(x=0,y=20,height=80,width=1000)
                #b1=Button(f4,text="<--",font=("",15),bg="blue",fg="white",command=m)
                #b1.place(x=10,y=10)
                cur.execute("select * from foods where type='world best food' and nameofood='Kale'")
                h=cur.fetchall()
                for m in h:
                    u3=Label(f11,text="Energy:",bg="yellow",fg="black")
                    u3.place(x=200,y=100)
                    u4=Label(f11,text=m[2],bg="yellow",fg="black")
                    u4.place(x=300,y=100)

                    u5=Label(f11,text="Carbs:",bg="yellow",fg="black")
                    u5.place(x=200,y=150)
                    u6=Label(f11,text=m[3],bg="yellow",fg="black")
                    u6.place(x=300,y=150)

                    u7=Label(f11,text="Fat:",bg="yellow",fg="black")
                    u7.place(x=200,y=200)
                    u8=Label(f11,text=m[4],bg="yellow",fg="black")
                    u8.place(x=300,y=200)

                    u9=Label(f11,text="Fibre:",bg="yellow",fg="black")
                    u9.place(x=200,y=250)
                    u10=Label(f11,text=m[5],bg="yellow",fg="black")
                    u10.place(x=300,y=250)
                     
                    u11=Label(f11,text="Protein:",bg="yellow",fg="black")
                    u11.place(x=200,y=300)
                    u12=Label(f11,text=m[6],bg="yellow",fg="black")
                    u12.place(x=300,y=300)

                    u13=Label(f11,text="Calcium:",bg="yellow",fg="black")
                    u13.place(x=200,y=350)
                    u14=Label(f11,text=m[7],bg="yellow",fg="black")
                    u14.place(x=300,y=350)

                    u15=Label(f11,text="Iron:",bg="yellow",fg="black")
                    u15.place(x=200,y=400)
                    u16=Label(f11,text=m[8],bg="yellow",fg="black")
                    u16.place(x=300,y=400)

                    u17=Label(f11,text="Magnesium:",bg="yellow",fg="black")
                    u17.place(x=200,y=450)
                    u18=Label(f11,text=m[9],bg="yellow",fg="black")
                    u18.place(x=300,y=450)

                    u19=Label(f11,text="Zinc:",bg="yellow",fg="black")
                    u19.place(x=200,y=500)
                    u20=Label(f11,text=m[10],bg="yellow",fg="black")
                    u20.place(x=300,y=500)
                bk=Button(f11,text="<--",fg="black",bg="yellow",command=z)
                bk.place(x=10,y=500,width=30,height=30)
            b2=Button(f9,text="Kale",font=("",30),bg="red",fg="white",
                  activebackground="white",activeforeground="black",command=kale)
            b2.place(x=500,y=30,width=450,height=100)
            def spinach():
                f12=Frame(bg="lightblue")
                f12.place(x=0,y=0,width=1000,height=1000)
                vb=Label(f12,text="SPINACH",bg="black",fg="red",font=("",40))
                vb.place(x=0,y=20,height=80,width=1000)
                #b1=Button(f4,text="<--",font=("",15),bg="blue",fg="white",command=m)
                #b1.place(x=10,y=10)
                cur.execute("select * from foods where type='world best food' and nameofood='spinach'")
                h=cur.fetchall()
                for m in h:
                    u3=Label(f12,text="Energy:",bg="yellow",fg="black")
                    u3.place(x=200,y=100)
                    u4=Label(f12,text=m[2],bg="yellow",fg="black")
                    u4.place(x=300,y=100)

                    u5=Label(f12,text="Carbs:",bg="yellow",fg="black")
                    u5.place(x=200,y=150)
                    u6=Label(f12,text=m[3],bg="yellow",fg="black")
                    u6.place(x=300,y=150)

                    u7=Label(f12,text="Fat:",bg="yellow",fg="black")
                    u7.place(x=200,y=200)
                    u8=Label(f12,text=m[4],bg="yellow",fg="black")
                    u8.place(x=300,y=200)

                    u9=Label(f12,text="Fibre:",bg="yellow",fg="black")
                    u9.place(x=200,y=250)
                    u10=Label(f12,text=m[5],bg="yellow",fg="black")
                    u10.place(x=300,y=250)
                     
                    u11=Label(f12,text="Protein:",bg="yellow",fg="black")
                    u11.place(x=200,y=300)
                    u12=Label(f12,text=m[6],bg="yellow",fg="black")
                    u12.place(x=300,y=300)

                    u13=Label(f12,text="Calcium:",bg="yellow",fg="black")
                    u13.place(x=200,y=350)
                    u14=Label(f12,text=m[7],bg="yellow",fg="black")
                    u14.place(x=300,y=350)

                    u15=Label(f12,text="Iron:",bg="yellow",fg="black")
                    u15.place(x=200,y=400)
                    u16=Label(f12,text=m[8],bg="yellow",fg="black")
                    u16.place(x=300,y=400)

                    u17=Label(f12,text="Magnesium:",bg="yellow",fg="black")
                    u17.place(x=200,y=450)
                    u18=Label(f12,text=m[9],bg="yellow",fg="black")
                    u18.place(x=300,y=450)

                    u19=Label(f12,text="Zinc:",bg="yellow",fg="black")
                    u19.place(x=200,y=500)
                    u20=Label(f12,text=m[10],bg="yellow",fg="black")
                    u20.place(x=300,y=500)
                bk=Button(f12,text="<--",fg="black",bg="yellow",command=z)
                bk.place(x=10,y=500,width=30,height=30)
            b3=Button(f9,text="spinach",font=("",30),bg="green",fg="white",
                  activebackground="white",activeforeground="black",command=spinach)
            b3.place(x=25,y=150,width=450,height=100)
            def pumpkinseeds():
                f13=Frame(bg="lightblue")
                f13.place(x=0,y=0,width=1000,height=1000)
                vb=Label(f13,text="PUMPKIN SEEDS",bg="black",fg="red",font=("",40))
                vb.place(x=0,y=20,height=80,width=1000)
                #b1=Button(f4,text="<--",font=("",15),bg="blue",fg="white",command=m)
                #b1.place(x=10,y=10)
                cur.execute("select * from foods where type='world best food' and nameofood='Pumpkin seeds'")
                h=cur.fetchall()
                for m in h:
                    u3=Label(f13,text="Energy:",bg="yellow",fg="black")
                    u3.place(x=200,y=100)
                    u4=Label(f13,text=m[2],bg="yellow",fg="black")
                    u4.place(x=300,y=100)

                    u5=Label(f13,text="Carbs:",bg="yellow",fg="black")
                    u5.place(x=200,y=150)
                    u6=Label(f13,text=m[3],bg="yellow",fg="black")
                    u6.place(x=300,y=150)

                    u7=Label(f13,text="Fat:",bg="yellow",fg="black")
                    u7.place(x=200,y=200)
                    u8=Label(f13,text=m[4],bg="yellow",fg="black")
                    u8.place(x=300,y=200)

                    u9=Label(f13,text="Fibre:",bg="yellow",fg="black")
                    u9.place(x=200,y=250)
                    u10=Label(f13,text=m[5],bg="yellow",fg="black")
                    u10.place(x=300,y=250)
                     
                    u11=Label(f13,text="Protein:",bg="yellow",fg="black")
                    u11.place(x=200,y=300)
                    u12=Label(f13,text=m[6],bg="yellow",fg="black")
                    u12.place(x=300,y=300)

                    u13=Label(f13,text="Calcium:",bg="yellow",fg="black")
                    u13.place(x=200,y=350)
                    u14=Label(f13,text=m[7],bg="yellow",fg="black")
                    u14.place(x=300,y=350)

                    u15=Label(f13,text="Iron:",bg="yellow",fg="black")
                    u15.place(x=200,y=400)
                    u16=Label(f13,text=m[8],bg="yellow",fg="black")
                    u16.place(x=300,y=400)

                    u17=Label(f13,text="Magnesium:",bg="yellow",fg="black")
                    u17.place(x=200,y=450)
                    u18=Label(f13,text=m[9],bg="yellow",fg="black")
                    u18.place(x=300,y=450)

                    u19=Label(f13,text="Zinc:",bg="yellow",fg="black")
                    u19.place(x=200,y=500)
                    u20=Label(f13,text=m[10],bg="yellow",fg="black")
                    u20.place(x=300,y=500)
                bk=Button(f13,text="<--",fg="black",bg="yellow",command=z)
                bk.place(x=10,y=500,width=30,height=30)
            b4=Button(f9,text="Pumpkin seeds",font=("",30),bg="orange",fg="white",
                  activebackground="white",activeforeground="black",command=pumpkinseeds)
            b4.place(x=500,y=150,width=450,height=100)
            def tomatillo():
                f14=Frame(bg="lightblue")
                f14.place(x=0,y=0,width=1000,height=1000)
                vb=Label(f14,text="TOMATILLO",bg="black",fg="red",font=("",40))
                vb.place(x=0,y=20,height=80,width=1000)
                #b1=Button(f4,text="<--",font=("",15),bg="blue",fg="white",command=m)
                #b1.place(x=10,y=10)
                cur.execute("select * from foods where type='world best food' and nameofood='tomatillo'")
                h=cur.fetchall()
                for m in h:
                    u3=Label(f14,text="Energy:",bg="yellow",fg="black")
                    u3.place(x=200,y=100)
                    u4=Label(f14,text=m[2],bg="yellow",fg="black")
                    u4.place(x=300,y=100)

                    u5=Label(f14,text="Carbs:",bg="yellow",fg="black")
                    u5.place(x=200,y=150)
                    u6=Label(f14,text=m[3],bg="yellow",fg="black")
                    u6.place(x=300,y=150)

                    u7=Label(f14,text="Fat:",bg="yellow",fg="black")
                    u7.place(x=200,y=200)
                    u8=Label(f14,text=m[4],bg="yellow",fg="black")
                    u8.place(x=300,y=200)

                    u9=Label(f14,text="Fibre:",bg="yellow",fg="black")
                    u9.place(x=200,y=250)
                    u10=Label(f14,text=m[5],bg="yellow",fg="black")
                    u10.place(x=300,y=250)
                     
                    u11=Label(f14,text="Protein:",bg="yellow",fg="black")
                    u11.place(x=200,y=300)
                    u12=Label(f14,text=m[6],bg="yellow",fg="black")
                    u12.place(x=300,y=300)

                    u13=Label(f14,text="Calcium:",bg="yellow",fg="black")
                    u13.place(x=200,y=350)
                    u14=Label(f14,text=m[7],bg="yellow",fg="black")
                    u14.place(x=300,y=350)

                    u15=Label(f14,text="Iron:",bg="yellow",fg="black")
                    u15.place(x=200,y=400)
                    u16=Label(f14,text=m[8],bg="yellow",fg="black")
                    u16.place(x=300,y=400)

                    u17=Label(f14,text="Magnesium:",bg="yellow",fg="black")
                    u17.place(x=200,y=450)
                    u18=Label(f14,text=m[9],bg="yellow",fg="black")
                    u18.place(x=300,y=450)

                    u19=Label(f14,text="Zinc:",bg="yellow",fg="black")
                    u19.place(x=200,y=500)
                    u20=Label(f14,text=m[10],bg="yellow",fg="black")
                    u20.place(x=300,y=500)
                bk=Button(f14,text="<--",fg="black",bg="yellow",command=z)
                bk.place(x=10,y=500,width=30,height=30)
            b5=Button(f9,text="Tomatillo",font=("",30),bg="purple",fg="white",
                  activebackground="white",activeforeground="black",command=tomatillo)
            b5.place(x=25,y=270,width=450,height=100)
            def raspberry():
                f15=Frame(bg="lightblue")
                f15.place(x=0,y=0,width=1000,height=1000)
                vb=Label(f15,text="RASPBERRY",bg="black",fg="red",font=("",40))
                vb.place(x=0,y=20,height=80,width=1000)
                #b1=Button(f4,text="<--",font=("",15),bg="blue",fg="white",command=m)
                #b1.place(x=10,y=10)
                cur.execute("select * from foods where type='world best food' and nameofood='Raspberry'")
                h=cur.fetchall()
                for m in h:
                    
                    u3=Label(f15,text="Energy:",bg="yellow",fg="black")
                    u3.place(x=200,y=100)
                    u4=Label(f15,text=m[2],bg="yellow",fg="black")
                    u4.place(x=300,y=100)

                    u5=Label(f15,text="Carbs:",bg="yellow",fg="black")
                    u5.place(x=200,y=150)
                    u6=Label(f15,text=m[3],bg="yellow",fg="black")
                    u6.place(x=300,y=150)

                    u7=Label(f15,text="Fat:",bg="yellow",fg="black")
                    u7.place(x=200,y=200)
                    u8=Label(f15,text=m[4],bg="yellow",fg="black")
                    u8.place(x=300,y=200)

                    u9=Label(f15,text="Fibre:",bg="yellow",fg="black")
                    u9.place(x=200,y=250)
                    u10=Label(f15,text=m[5],bg="yellow",fg="black")
                    u10.place(x=300,y=250)
                     
                    u11=Label(f15,text="Protein:",bg="yellow",fg="black")
                    u11.place(x=200,y=300)
                    u12=Label(f15,text=m[6],bg="yellow",fg="black")
                    u12.place(x=300,y=300)

                    u13=Label(f15,text="Calcium:",bg="yellow",fg="black")
                    u13.place(x=200,y=350)
                    u14=Label(f15,text=m[7],bg="yellow",fg="black")
                    u14.place(x=300,y=350)

                    u15=Label(f15,text="Iron:",bg="yellow",fg="black")
                    u15.place(x=200,y=400)
                    u16=Label(f15,text=m[8],bg="yellow",fg="black")
                    u16.place(x=300,y=400)

                    u17=Label(f15,text="Magnesium:",bg="yellow",fg="black")
                    u17.place(x=200,y=450)
                    u18=Label(f15,text=m[9],bg="yellow",fg="black")
                    u18.place(x=300,y=450)

                    u19=Label(f15,text="Zinc:",bg="yellow",fg="black")
                    u19.place(x=200,y=500)
                    u20=Label(f15,text=m[10],bg="yellow",fg="black")
                    u20.place(x=300,y=500)
                bk=Button(f15,text="<--",fg="black",bg="yellow",command=z)
                bk.place(x=10,y=500,width=30,height=30)

            b6=Button(f9,text="Raspberry",font=("Fruits",30),bg="magenta",fg="white",
                  activebackground="white",activeforeground="black",command=raspberry)
            b6.place(x=500,y=270,width=450,height=100)
        b2=Button(f1,text="World best foods",font=("",30),bg="red",fg="white",
                  activebackground="white",activeforeground="black",command=n)
        b2.place(x=500,y=30,width=450,height=100)
        def h():
            f16=Frame(bg="lightblue")
            f16.place(x=0,y=0,width=1000,height=1000)
            b16=Button(f16,text="<--",fg="black",bg="yellow",command=z)
            b16.place(x=10,y=500,width=30,height=30)

            def x():
                
                f17=Frame(bg="lightblue")
                f17.place(x=0,y=0,width=1000,height=1000)
                def xx():
                    f18=Frame(bg="lightblue")
                    f18.place(x=0,y=0,width=1000,height=1000)
                    u2=Label(f18,text="AVACADO",bg="black",fg="red",font=("",40))
                    u2.place(x=0,y=20,height=80,width=1000)

                    cur.execute("select * from foodss where type='Foods heal your body' and part='hair' and nameofood='Avacado'")
                    h=cur.fetchall()
                    for m in h:
                        u3=Label(f18,text="Energy(in kcal):",bg="lightblue",fg="black",font=("",15))
                        u3.place(x=200,y=100)
                        u4=Label(f18,text=m[3],bg="lightblue",fg="black",font=("",15))
                        u4.place(x=350,y=100)

                        u5=Label(f18,text="Carbs(in g):",bg="lightblue",fg="black",font=("",15))
                        u5.place(x=200,y=150)
                        u6=Label(f18,text=m[4],bg="lightblue",fg="black",font=("",15))
                        u6.place(x=350,y=150)

                        u7=Label(f18,text="Fat(in g):",bg="lightblue",fg="black",font=("",15))
                        u7.place(x=200,y=200)
                        u8=Label(f18,text=m[5],bg="lightblue",fg="black",font=("",15))
                        u8.place(x=350,y=200)

                        u9=Label(f18,text="Fibre(in g):",bg="lightblue",fg="black",font=("",15))
                        u9.place(x=200,y=250)
                        u10=Label(f18,text=m[6],bg="lightblue",fg="black",font=("",15))
                        u10.place(x=350,y=250)
                         
                        u11=Label(f18,text="Protein(in g):",bg="lightblue",fg="black",font=("",15))
                        u11.place(x=200,y=300)
                        u12=Label(f18,text=m[7],bg="lightblue",fg="black",font=("",15))
                        u12.place(x=350,y=300)

                        u13=Label(f18,text="Calcium(in mg):",bg="lightblue",fg="black",font=("",15))
                        u13.place(x=200,y=350)
                        u14=Label(f18,text=m[8],bg="lightblue",fg="black",font=("",15))
                        u14.place(x=350,y=350)

                        u15=Label(f18,text="Iron(in mg):",bg="lightblue",fg="black",font=("",15))
                        u15.place(x=200,y=400)
                        u16=Label(f18,text=m[9],bg="lightblue",fg="black",font=("",15))
                        u16.place(x=350,y=400)

                        u17=Label(f18,text="Magnesium(in mg):",bg="lightblue",fg="black",font=("",15))
                        u17.place(x=200,y=450)
                        u18=Label(f18,text=m[10],bg="lightblue",fg="black",font=("",15))
                        u18.place(x=355,y=450)

                        u19=Label(f18,text="Zinc(in mg):",bg="lightblue",fg="black",font=("",15))
                        u19.place(x=200,y=500)
                        u20=Label(f18,text=m[11],bg="lightblue",fg="black",font=("",15))
                        u20.place(x=350,y=500)
                    bk=Button(f18,text="<--",fg="black",bg="yellow",command=z)
                    bk.place(x=10,y=500,width=30,height=30)
                b1=Button(f17,text="Avacado",font=("",30),bg="purple",fg="white",
                  activebackground="white",activeforeground="black",command=xx)
                b1.place(x=25,y=30,width=450,height=100)
                def xy():
                    f19=Frame(bg="lightblue")
                    f19.place(x=0,y=0,width=1000,height=1000)
                    cur.execute("select * from foodss where type='Foods heal your body' and part='hair' and nameofood='Sunflower seeds'")
                    h=cur.fetchall()
                    for m in h:
                        u3=Label(f19,text="Energy:",bg="yellow",fg="black")
                        u3.place(x=200,y=100)
                        u4=Label(f19,text=m[3],bg="yellow",fg="black")
                        u4.place(x=300,y=100)

                        u5=Label(f19,text="Carbs:",bg="yellow",fg="black")
                        u5.place(x=200,y=150)
                        u6=Label(f19,text=m[4],bg="yellow",fg="black")
                        u6.place(x=300,y=150)

                        u7=Label(f19,text="Fat:",bg="yellow",fg="black")
                        u7.place(x=200,y=200)
                        u8=Label(f19,text=m[5],bg="yellow",fg="black")
                        u8.place(x=300,y=200)

                        u9=Label(f19,text="Fibre:",bg="yellow",fg="black")
                        u9.place(x=200,y=250)
                        u10=Label(f19,text=m[6],bg="yellow",fg="black")
                        u10.place(x=300,y=250)
                         
                        u11=Label(f19,text="Protein:",bg="yellow",fg="black")
                        u11.place(x=200,y=300)
                        u12=Label(f19,text=m[7],bg="yellow",fg="black")
                        u12.place(x=300,y=300)

                        u13=Label(f19,text="Calcium:",bg="yellow",fg="black")
                        u13.place(x=200,y=350)
                        u14=Label(f19,text=m[8],bg="yellow",fg="black")
                        u14.place(x=300,y=350)

                        u15=Label(f19,text="Iron:",bg="yellow",fg="black")
                        u15.place(x=200,y=400)
                        u16=Label(f19,text=m[9],bg="yellow",fg="black")
                        u16.place(x=300,y=400)

                        u17=Label(f19,text="Magnesium:",bg="yellow",fg="black")
                        u17.place(x=200,y=450)
                        u18=Label(f19,text=m[10],bg="yellow",fg="black")
                        u18.place(x=300,y=450)

                        u19=Label(f19,text="Zinc:",bg="yellow",fg="black")
                        u19.place(x=200,y=500)
                        u20=Label(f19,text=m[11],bg="yellow",fg="black")
                        u20.place(x=300,y=500)
                    bk=Button(f19,text="<--",fg="black",bg="yellow",command=z)
                    bk.place(x=10,y=500,width=30,height=30)
                b2=Button(f17,text="Sunflower seeds",font=("",30),bg="green",fg="white",
                  activebackground="white",activeforeground="black",command=xy)
                b2.place(x=500,y=30,width=450,height=100)
                
            b1=Button(f16,text="Hair",font=("",30),bg="Orange",fg="white",
                  activebackground="white",activeforeground="black",command=x)
            b1.place(x=25,y=30,width=450,height=100)
            def h():
                f16=Frame(bg="lightblue")
                f16.place(x=0,y=0,width=1000,height=1000)
                def x1():
                    
                    f20=Frame(bg="lightblue")
                    f20.place(x=0,y=0,width=1000,height=1000)
                    def xx1():
                        f21=Frame(bg="lightblue")
                        f21.place(x=0,y=0,width=1000,height=1000)
                        cur.execute("select * from foodss where type='Foods heal your body' and part='skin' and nameofood='Blue berries'")
                        h=cur.fetchall()
                        for m in h:
                            u3=Label(f21,text="Energy:",bg="yellow",fg="black")
                            u3.place(x=200,y=100)
                            u4=Label(f21,text=m[3],bg="yellow",fg="black")
                            u4.place(x=300,y=100)

                            u5=Label(f21,text="Carbs:",bg="yellow",fg="black")
                            u5.place(x=200,y=150)
                            u6=Label(f21,text=m[4],bg="yellow",fg="black")
                            u6.place(x=300,y=150)

                            u7=Label(f21,text="Fat:",bg="yellow",fg="black")
                            u7.place(x=200,y=200)
                            u8=Label(f21,text=m[5],bg="yellow",fg="black")
                            u8.place(x=300,y=200)

                            u9=Label(f21,text="Fibre:",bg="yellow",fg="black")
                            u9.place(x=200,y=250)
                            u10=Label(f21,text=m[6],bg="yellow",fg="black")
                            u10.place(x=300,y=250)
                             
                            u11=Label(f21,text="Protein:",bg="yellow",fg="black")
                            u11.place(x=200,y=300)
                            u12=Label(f21,text=m[7],bg="yellow",fg="black")
                            u12.place(x=300,y=300)

                            u13=Label(f21,text="Calcium:",bg="yellow",fg="black")
                            u13.place(x=200,y=350)
                            u14=Label(f21,text=m[8],bg="yellow",fg="black")
                            u14.place(x=300,y=350)

                            u15=Label(f21,text="Iron:",bg="yellow",fg="black")
                            u15.place(x=200,y=400)
                            u16=Label(f21,text=m[9],bg="yellow",fg="black")
                            u16.place(x=300,y=400)

                            u17=Label(f21,text="Magnesium:",bg="yellow",fg="black")
                            u17.place(x=200,y=450)
                            u18=Label(f21,text=m[10],bg="yellow",fg="black")
                            u18.place(x=300,y=450)

                            u19=Label(f21,text="Zinc:",bg="yellow",fg="black")
                            u19.place(x=200,y=500)
                            u20=Label(f21,text=m[11],bg="yellow",fg="black")
                            u20.place(x=300,y=500)
                    b1=Button(f17,text="Black berries",font=("",30),bg="purple",fg="white",
                      activebackground="white",activeforeground="black",command=xx1)
                    b1.place(x=25,y=30,width=450,height=100)
                    def xy1():
                        f22=Frame(bg="lightblue")
                        f22.place(x=0,y=0,width=1000,height=1000)
                        cur.execute("select * from foodss where type='Foods heal your body' and part='hair' and nameofood='Sunflower seeds'")
                        h=cur.fetchall()
                        for m in h:
                            u3=Label(f22,text="Energy:",bg="yellow",fg="black")
                            u3.place(x=200,y=100)
                            u4=Label(f22,text=m[3],bg="yellow",fg="black")
                            u4.place(x=300,y=100)

                            u5=Label(f22,text="Carbs:",bg="yellow",fg="black")
                            u5.place(x=200,y=150)
                            u6=Label(f22,text=m[4],bg="yellow",fg="black")
                            u6.place(x=300,y=150)

                            u7=Label(f22,text="Fat:",bg="yellow",fg="black")
                            u7.place(x=200,y=200)
                            u8=Label(f22,text=m[5],bg="yellow",fg="black")
                            u8.place(x=300,y=200)

                            u9=Label(f22,text="Fibre:",bg="yellow",fg="black")
                            u9.place(x=200,y=250)
                            u10=Label(f22,text=m[6],bg="yellow",fg="black")
                            u10.place(x=300,y=250)
                             
                            u11=Label(f22,text="Protein:",bg="yellow",fg="black")
                            u11.place(x=200,y=300)
                            u12=Label(f22,text=m[7],bg="yellow",fg="black")
                            u12.place(x=300,y=300)

                            u13=Label(f22,text="Calcium:",bg="yellow",fg="black")
                            u13.place(x=200,y=350)
                            u14=Label(f22,text=m[8],bg="yellow",fg="black")
                            u14.place(x=300,y=350)

                            u15=Label(f22,text="Iron:",bg="yellow",fg="black")
                            u15.place(x=200,y=400)
                            u16=Label(f22,text=m[9],bg="yellow",fg="black")
                            u16.place(x=300,y=400)

                            u17=Label(f22,text="Magnesium:",bg="yellow",fg="black")
                            u17.place(x=200,y=450)
                            u18=Label(f22,text=m[10],bg="yellow",fg="black")
                            u18.place(x=300,y=450)

                            u19=Label(f22,text="Zinc:",bg="yellow",fg="black")
                            u19.place(x=200,y=500)
                            u20=Label(f22,text=m[11],bg="yellow",fg="black")
                            u20.place(x=300,y=500)
                    b2=Button(f17,text="Figs",font=("",30),bg="green",fg="white",
                    activebackground="white",activeforeground="black",command=xy1)
                    b2.place(x=500,y=30,width=450,height=100)



            
                
            b2=Button(f16,text="Skin",font=("",30),bg="red",fg="white",
            activebackground="white",activeforeground="black",command=x)
            b2.place(x=500,y=30,width=450,height=100)
            def h():
                f16=Frame(bg="lightblue")
                f16.place(x=0,y=0,width=1000,height=1000)
                def x():
                    
                    f23=Frame(bg="lightblue")
                    f23.place(x=0,y=0,width=1000,height=1000)
                    def xx():
                        f25=Frame(bg="lightblue")
                        f25.place(x=0,y=0,width=1000,height=1000)
                        cur.execute("select * from foodss where type='Foods heal your body' and part='asthma' and nameofood='AvacadoPomegranate")
                        h=cur.fetchall()
                        for m in h:
                            u3=Label(f25,text="Energy:",bg="yellow",fg="black")
                            u3.place(x=200,y=100)
                            u4=Label(f25,text=m[3],bg="yellow",fg="black")
                            u4.place(x=300,y=100)

                            u5=Label(f25,text="Carbs:",bg="yellow",fg="black")
                            u5.place(x=200,y=150)
                            u6=Label(f25,text=m[4],bg="yellow",fg="black")
                            u6.place(x=300,y=150)

                            u7=Label(f25,text="Fat:",bg="yellow",fg="black")
                            u7.place(x=200,y=200)
                            u8=Label(f25,text=m[5],bg="yellow",fg="black")
                            u8.place(x=300,y=200)

                            u9=Label(f25,text="Fibre:",bg="yellow",fg="black")
                            u9.place(x=200,y=250)
                            u10=Label(f25,text=m[6],bg="yellow",fg="black")
                            u10.place(x=300,y=250)
                             
                            u11=Label(f25,text="Protein:",bg="yellow",fg="black")
                            u11.place(x=200,y=300)
                            u12=Label(f18,text=m[7],bg="yellow",fg="black")
                            u12.place(x=300,y=300)

                            u13=Label(f25,text="Calcium:",bg="yellow",fg="black")
                            u13.place(x=200,y=350)
                            u14=Label(f25,text=m[8],bg="yellow",fg="black")
                            u14.place(x=300,y=350)

                            u15=Label(f25,text="Iron:",bg="yellow",fg="black")
                            u15.place(x=200,y=400)
                            u16=Label(f18,text=m[9],bg="yellow",fg="black")
                            u16.place(x=300,y=400)

                            u17=Label(f25,text="Magnesium:",bg="yellow",fg="black")
                            u17.place(x=200,y=450)
                            u18=Label(f25,text=m[10],bg="yellow",fg="black")
                            u18.place(x=300,y=450)

                            u19=Label(f25,text="Zinc:",bg="yellow",fg="black")
                            u19.place(x=200,y=500)
                            u20=Label(f25,text=m[11],bg="yellow",fg="black")
                            u20.place(x=300,y=500)
                b1=Button(f23,text="Pomegranate",font=("",30),bg="purple",fg="white",
                activebackground="white",activeforeground="black",command=xx)
                b1.place(x=25,y=30,width=450,height=100)
                def xy():
                    f26=Frame(bg="lightblue")
                    f26.place(x=0,y=0,width=1000,height=1000)
                    cur.execute("select * from foodss where type='Foods heal your body' and part='asthma' and nameofood='Flax seeds'")
                    h=cur.fetchall()
                    for m in h:
                        u3=Label(f26,text="Energy:",bg="yellow",fg="black")
                        u3.place(x=200,y=100)
                        u4=Label(f26,text=m[3],bg="yellow",fg="black")
                        u4.place(x=300,y=100)

                        u5=Label(f26,text="Carbs:",bg="yellow",fg="black")
                        u5.place(x=200,y=150)
                        u6=Label(f26,text=m[4],bg="yellow",fg="black")
                        u6.place(x=300,y=150)

                        u7=Label(f26,text="Fat:",bg="yellow",fg="black")
                        u7.place(x=200,y=200)
                        u8=Label(f26,text=m[5],bg="yellow",fg="black")
                        u8.place(x=300,y=200)

                        u9=Label(f26,text="Fibre:",bg="yellow",fg="black")
                        u9.place(x=200,y=250)
                        u10=Label(f26,text=m[6],bg="yellow",fg="black")
                        u10.place(x=300,y=250)
                         
                        u11=Label(f26,text="Protein:",bg="yellow",fg="black")
                        u11.place(x=200,y=300)
                        u12=Label(f26,text=m[7],bg="yellow",fg="black")
                        u12.place(x=300,y=300)

                        u13=Label(f26,text="Calcium:",bg="yellow",fg="black")
                        u13.place(x=200,y=350)
                        u14=Label(f26,text=m[8],bg="yellow",fg="black")
                        u14.place(x=300,y=350)

                        u15=Label(f26,text="Iron:",bg="yellow",fg="black")
                        u15.place(x=200,y=400)
                        u16=Label(f26,text=m[9],bg="yellow",fg="black")
                        u16.place(x=300,y=400)

                        u17=Label(f26,text="Magnesium:",bg="yellow",fg="black")
                        u17.place(x=200,y=450)
                        u18=Label(f26,text=m[10],bg="yellow",fg="black")
                        u18.place(x=300,y=450)

                        u19=Label(f26,text="Zinc:",bg="yellow",fg="black")
                        u19.place(x=200,y=500)
                        u20=Label(f26,text=m[11],bg="yellow",fg="black")
                        u20.place(x=300,y=500)
                b2=Button(f23,text="Flax seeds",font=("",30),bg="green",fg="white",
                activebackground="white",activeforeground="black",command=xy)
                b2.place(x=500,y=30,width=450,height=100)
            b3=Button(f16,text="Asthma",font=("",30),bg="green",fg="white",
            activebackground="white",activeforeground="black",command=x)
            b3.place(x=25,y=150,width=450,height=100)
            def h():
                f16a=Frame(bg="lightblue")
                f16a.place(x=0,y=0,width=1000,height=1000)
                def x():
                    
                    f27=Frame(bg="lightblue")
                    f27.place(x=0,y=0,width=1000,height=1000)
                    def xx():
                        f28=Frame(bg="lightblue")
                        f28.place(x=0,y=0,width=1000,height=1000)
                        cur.execute("select * from foodss where type='Foods heal your body' and part='fatigue' and nameofood='Banana'")
                        h=cur.fetchall()
                        for m in h:
                            u3=Label(f28,text="Energy:",bg="yellow",fg="black")
                            u3.place(x=200,y=100)
                            u4=Label(f28,text=m[3],bg="yellow",fg="black")
                            u4.place(x=300,y=100)

                            u5=Label(f8,text="Carbs:",bg="yellow",fg="black")
                            u5.place(x=200,y=150)
                            u6=Label(f28,text=m[4],bg="yellow",fg="black")
                            u6.place(x=300,y=150)

                            u7=Label(f28,text="Fat:",bg="yellow",fg="black")
                            u7.place(x=200,y=200)
                            u8=Label(f28,text=m[5],bg="yellow",fg="black")
                            u8.place(x=300,y=200)

                            u9=Label(f28,text="Fibre:",bg="yellow",fg="black")
                            u9.place(x=200,y=250)
                            u10=Label(f28,text=m[6],bg="yellow",fg="black")
                            u10.place(x=300,y=250)
                             
                            u11=Label(f28,text="Protein:",bg="yellow",fg="black")
                            u11.place(x=200,y=300)
                            u12=Label(f18,text=m[7],bg="yellow",fg="black")
                            u12.place(x=300,y=300)

                            u13=Label(f28,text="Calcium:",bg="yellow",fg="black")
                            u13.place(x=200,y=350)
                            u14=Label(f28,text=m[8],bg="yellow",fg="black")
                            u14.place(x=300,y=350)

                            u15=Label(f28,text="Iron:",bg="yellow",fg="black")
                            u15.place(x=200,y=400)
                            u16=Label(f28,text=m[9],bg="yellow",fg="black")
                            u16.place(x=300,y=400)

                            u17=Label(f28,text="Magnesium:",bg="yellow",fg="black")
                            u17.place(x=200,y=450)
                            u18=Label(f28,text=m[10],bg="yellow",fg="black")
                            u18.place(x=300,y=450)

                            u19=Label(f28,text="Zinc:",bg="yellow",fg="black")
                            u19.place(x=200,y=500)
                            u20=Label(f28,text=m[11],bg="yellow",fg="black")
                            u20.place(x=300,y=500)
                b1=Button(f27,text="Banana",font=("",30),bg="purple",fg="white",
                      activebackground="white",activeforeground="black",command=xx)
                b1.place(x=25,y=30,width=450,height=100)
                def xy():
                    f29=Frame(bg="lightblue")
                    f29.place(x=0,y=0,width=1000,height=1000)
                    cur.execute("select * from foodss where type='Foods heal your body' and part='fatigue' and nameofood='Watermelon'")
                    h=cur.fetchall()
                    for m in h:
                        u3=Label(f29,text="Energy:",bg="yellow",fg="black")
                        u3.place(x=200,y=100)
                        u4=Label(f29,text=m[3],bg="yellow",fg="black")
                        u4.place(x=300,y=100)

                        u5=Label(f29,text="Carbs:",bg="yellow",fg="black")
                        u5.place(x=200,y=150)
                        u6=Label(f29,text=m[4],bg="yellow",fg="black")
                        u6.place(x=300,y=150)

                        u7=Label(f29,text="Fat:",bg="yellow",fg="black")
                        u7.place(x=200,y=200)
                        u8=Label(f29,text=m[5],bg="yellow",fg="black")
                        u8.place(x=300,y=200)

                        u9=Label(f29,text="Fibre:",bg="yellow",fg="black")
                        u9.place(x=200,y=250)
                        u10=Label(f29,text=m[6],bg="yellow",fg="black")
                        u10.place(x=300,y=250)
                         
                        u11=Label(f29,text="Protein:",bg="yellow",fg="black")
                        u11.place(x=200,y=300)
                        u12=Label(f29,text=m[7],bg="yellow",fg="black")
                        u12.place(x=300,y=300)

                        u13=Label(f29,text="Calcium:",bg="yellow",fg="black")
                        u13.place(x=200,y=350)
                        u14=Label(f29,text=m[8],bg="yellow",fg="black")
                        u14.place(x=300,y=350)

                        u15=Label(f29,text="Iron:",bg="yellow",fg="black")
                        u15.place(x=200,y=400)
                        u16=Label(f29,text=m[9],bg="yellow",fg="black")
                        u16.place(x=300,y=400)

                        u17=Label(f29,text="Magnesium:",bg="yellow",fg="black")
                        u17.place(x=200,y=450)
                        u18=Label(f29,text=m[10],bg="yellow",fg="black")
                        u18.place(x=300,y=450)

                        u19=Label(f29,text="Zinc:",bg="yellow",fg="black")
                        u19.place(x=200,y=500)
                        u20=Label(f29,text=m[11],bg="yellow",fg="black")
                        u20.place(x=300,y=500)
                b2=Button(f27,text="Watermelon",font=("",30),bg="green",fg="white",
                activebackground="white",activeforeground="black",command=xy)
                b2.place(x=500,y=30,width=450,height=100)
            b4=Button(f16,text="Fatigue",font=("",30),bg="orange",fg="white",
            activebackground="white",activeforeground="black",command=x)
            b4.place(x=500,y=150,width=450,height=100)

            b5=Button(f16,text="High BP",font=("",30),bg="purple",fg="white",
                  activebackground="white",activeforeground="black")
            b5.place(x=25,y=270,width=450,height=100)
            b6=Button(f16,text="Indigestion",font=("Fruits",30),bg="magenta",fg="white",
                  activebackground="white",activeforeground="black")
            b6.place(x=500,y=270,width=450,height=100)
        

                    

            
        b3=Button(f1,text="Food heal your body",font=("",30),bg="green",fg="white",
                  activebackground="white",activeforeground="black",command=h)
        b3.place(x=25,y=150,width=450,height=100)
        def tea():
            f30=Frame(bg="lightblue")
            f30.place(x=0,y=0,width=1000,height=1000)
            b30=Button(f30,text="<--",fg="black",bg="yellow",command=z)
            b30.place(x=10,y=500,width=30,height=30)

            def chamomile():
                f31=Frame(bg="lightblue")
                f31.place(x=0,y=0,width=1000,height=1000)
            
                u3=Label(f31,text="HERBAL TEA",bg="black",fg="red",font=("",40))
                u3.place(x=0,y=20,height=80,width=1000)
                
                cur.execute("select * from foods where type='Herbal Tea' and nameofood='Chamomile'")
                h=cur.fetchall()
                for m in h:
                     u3=Label(f31,text="Energy:",bg="lightblue",fg="black",font=("",15))
                     u3.place(x=200,y=100)
                     u4=Label(f31,text=m[2],bg="lightblue",fg="black",font=("",15))
                     u4.place(x=350,y=100)

                     u5=Label(f31,text="Carbs:",bg="lightblue",fg="black",font=("",15))
                     u5.place(x=200,y=150)
                     u6=Label(f31,text=m[3],bg="lightblue",fg="black",font=("",15))
                     u6.place(x=350,y=150)

                     u7=Label(f31,text="Fat:",bg="lightblue",fg="black",font=("",15))
                     u7.place(x=200,y=200)
                     u8=Label(f31,text=m[4],bg="lightblue",fg="black",font=("",15))
                     u8.place(x=350,y=200)

                     u9=Label(f31,text="Fibre:",bg="lightblue",fg="black",font=("",15))
                     u9.place(x=200,y=250)
                     u10=Label(f31,text=m[5],bg="lightblue",fg="black",font=("",15))
                     u10.place(x=350,y=250)
                     
                     u11=Label(f31,text="Protein:",bg="lightblue",fg="black",font=("",15))
                     u11.place(x=200,y=300)
                     u12=Label(f31,text=m[6],bg="lightblue",fg="black",font=("",15))
                     u12.place(x=350,y=300)

                     u13=Label(f31,text="Calcium:",bg="lightblue",fg="black",font=("",15))
                     u13.place(x=200,y=350)
                     u14=Label(f31,text=m[7],bg="lightblue",fg="black",font=("",15))
                     u14.place(x=350,y=350)

                     u15=Label(f31,text="Iron:",bg="lightblue",fg="black",font=("",15))
                     u15.place(x=200,y=400)
                     u16=Label(f31,text=m[8],bg="lightblue",fg="black",font=("",15))
                     u16.place(x=350,y=400)

                     u17=Label(f31,text="Magnesium:",bg="lightblue",fg="black",font=("",15))
                     u17.place(x=200,y=450)
                     u18=Label(f31,text=m[9],bg="lightblue",fg="black",font=("",15))
                     u18.place(x=350,y=450)

                     u19=Label(f31,text="Zinc:",bg="lightblue",fg="black",font=("",15))
                     u19.place(x=200,y=500)
                     u20=Label(f31,text=m[10],bg="lightblue",fg="black",font=("",15))
                     u20.place(x=350,y=500)
                bk=Button(f31,text="<--",fg="black",bg="yellow",command=z)
                bk.place(x=10,y=500,width=30,height=30)
                
            b1=Button(f30,text="Chamomile",font=("",30),bg="purple",fg="white",
            activebackground="white",activeforeground="black",command=chamomile)
            b1.place(x=30,y=30,width=450,height=100)
            def lemonbalm():
                f32=Frame(bg="lightblue")
                f32.place(x=0,y=0,width=1000,height=1000)
                u3=Label(f32,text="HERBAL TEA",bg="black",fg="red",font=("",40))
                u3.place(x=0,y=20,height=80,width=1000)
                
                cur.execute("select * from foods where type='Herbal Tea' and nameofood='Lemonbalm'")
                h=cur.fetchall()
                for m in h:
                     u3=Label(f32,text="Energy(in kcal):",bg="lightblue",fg="black")
                     u3.place(x=200,y=100)
                     u4=Label(f32,text=m[2],bg="lightblue",fg="black")
                     u4.place(x=300,y=100)

                     u5=Label(f32,text="Carbs(in g):",bg="lightblue",fg="black")
                     u5.place(x=200,y=150)
                     u6=Label(f32,text=m[3],bg="lightblue",fg="black")
                     u6.place(x=300,y=150)

                     u7=Label(f32,text="Fat(in g):",bg="lightblue",fg="black")
                     u7.place(x=200,y=200)
                     u8=Label(f32,text=m[4],bg="lightblue",fg="black")
                     u8.place(x=300,y=200)

                     u9=Label(f32,text="Fibre(in g):",bg="lightblue",fg="black")
                     u9.place(x=200,y=250)
                     u10=Label(f32,text=m[5],bg="lightblue",fg="black")
                     u10.place(x=300,y=250)
                     
                     u11=Label(f32,text="Protein(in g):",bg="lightblue",fg="black")
                     u11.place(x=200,y=300)
                     u12=Label(f32,text=m[6],bg="lightblue",fg="black")
                     u12.place(x=300,y=300)

                     u13=Label(f32,text="Calcium(in mg):",bg="lightblue",fg="black")
                     u13.place(x=200,y=350)
                     u14=Label(f32,text=m[7],bg="lightblue",fg="black")
                     u14.place(x=300,y=350)

                     u15=Label(f32,text="Iron(in mg):",bg="lightblue",fg="black")
                     u15.place(x=200,y=400)
                     u16=Label(f32,text=m[8],bg="lightblue",fg="black")
                     u16.place(x=300,y=400)

                     u17=Label(f32,text="Magnesium(in mg):",bg="lightblue",fg="black")
                     u17.place(x=200,y=450)
                     u18=Label(f32,text=m[9],bg="lightblue",fg="black")
                     u18.place(x=300,y=450)

                     u19=Label(f32,text="Zinc(in mg):",bg="lightblue",fg="black")
                     u19.place(x=200,y=500)
                     u20=Label(f32,text=m[10],bg="lightblue",fg="black")
                     u20.place(x=300,y=500)
                bk=Button(f32,text="<--",fg="black",bg="yellow",command=z)
                bk.place(x=10,y=500,width=30,height=30)
            b2=Button(f30,text="Lemonbalm",font=("",30),bg="navyblue",fg="white",
            activebackground="white",activeforeground="black",command=lemonbalm)
            b2.place(x=500,y=30,width=450,height=100)

        b4=Button(f1,text="Herbal Tea",font=("",30),bg="orange",fg="white",
                  activebackground="white",activeforeground="black",command=tea)
        b4.place(x=500,y=150,width=450,height=100)

        
        def water():
            f33=Frame(bg="lightblue")
            f33.place(x=0,y=0,width=1000,height=1000)
            b33=Button(f33,text="<--",fg="black",bg="yellow",command=z)
            b33.place(x=10,y=500,width=30,height=30)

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


        b7=Button(f1,text="Water Intake Calculator",font=("",30),bg="brown",fg="white",
                  activebackground="white",activeforeground="black",command=water)
        b7.place(x=500,y=270,width=450,height=100)
        def m():
            f34=Frame(bg="lightblue")
            f34.place(x=0,y=0,width=1000,height=1000)
            b34=Button(f34,text="<--",fg="black",bg="yellow",command=z)
            b34.place(x=10,y=500,width=30,height=30)

            u2=Label(f34,text="TIPS FOR HEALTHY LIFE",bg="black",fg="red",font=("",40))
            u2.place(x=0,y=20,height=80,width=1000)
            u3=Label(f34,text='YOGA',bg='orange',fg="black",font=("arial",15))
            u3.place(x=0,y=100,width=1000,height=50)
            u4=Label(f34,text='Yoga can boost your cognitive function and lowers stress.',bg='lightgrey',fg="black",font=("arial",12))
            u4.place(x=0,y=200,width=1000,height=50)
            def n():
                f35=Frame(bg="lightblue")
                f35.place(x=0,y=0,width=1000,height=1000)
                u2=Label(f35,text="TIPS FOR HEALTHY LIFE",bg="black",fg="red",font=("",40))
                u2.place(x=0,y=20,height=80,width=1000)
                u3=Label(f35,text='VITAMIN D',bg='lavender',fg="black",font=("arial",15))
                u3.place(x=0,y=100,width=1000,height=50)
                u4=Label(f35,text='Reduces spots and growths on skin.',bg='lightgrey',fg="black",font=("arial",12))
                u4.place(x=0,y=200,width=1000,height=50)
                def o():
                    f36=Frame(bg="lightblue")
                    f36.place(x=0,y=0,width=1000,height=1000)
                    u2=Label(f36,text="TIPS FOR HEALTHY LIFE",bg="black",fg="red",font=("",40))
                    u2.place(x=0,y=20,height=80,width=1000)
                    u3=Label(f36,text='STRETCHING',bg='lightgreen',fg="black",font=("arial",15))
                    u3.place(x=0,y=100,width=1000,height=50)
                    u4=Label(f36,text='Stretching increases the blood flow to your muscles and help avoid injuries.',bg='lightgrey',fg="black",font=("arial",12))
                    u4.place(x=0,y=200,width=1000,height=50)
                    #b3=Button(f36,text="-->",fg="black",bg="yellow",command=p)
                    #b3.place(x=900,y=500,width=30,height=30)
                    def p():
                        f37=Frame(bg="lightblue")
                        f37.place(x=0,y=0,width=1000,height=1000)
                        u2=Label(f37,text="TIPS FOR HEALTHY LIFE",bg="black",fg="red",font=("",40))
                        u2.place(x=0,y=20,height=80,width=1000)
                        u3=Label(f37,text='EAT LESS SALT',bg='pink',fg="black",font=("arial",15))
                        u3.place(x=0,y=100,width=1000,height=50)
                        u4=Label(f37,text='Eating too much salt can raise your BP.6g salt a day enough for adults',bg='lightgrey',fg="black",font=("arial",12))
                        u4.place(x=0,y=200,width=1000,height=50)
                        b4=Button(f37,text="-->",fg="black",bg="yellow")
                        b4.place(x=100,y=500,width=30,height=30)
                        b44=Button(f37,text="<--",fg="black",bg="yellow",command=o)
                        b44.place(x=100,y=500,width=30,height=30)
                        
                    b3=Button(f36,text="-->",fg="black",bg="yellow",command=p)
                    b3.place(x=900,y=500,width=30,height=30)
                    b33=Button(f36,text="<--",fg="black",bg="yellow",command=n)
                    b33.place(x=100,y=500,width=30,height=30)
                b2=Button(f35,text="-->",fg="black",bg="yellow",command=o)
                b2.place(x=900,y=500,width=30,height=30)
                b22=Button(f35,text="<--",fg="black",bg="yellow",command=m)
                b22.place(x=100,y=500,width=30,height=30)
            b1=Button(f34,text="-->",fg="black",bg="yellow",command=n)
            b1.place(x=900,y=500,width=30,height=30)
            #b4=Button(f34,text="<--",fg="black",bg="yellow")
            #b4.place(x=100,y=500,width=30,height=30)

        b8=Button(f1,text="Tips for healthy life",font=("",30),bg="navy",fg="white",
                  activebackground="white",activeforeground="black",command=m)
        b8.place(x=25,y=270,width=450,height=100)

        b5=Button(f1,text="Rainbow foods",font=("",30),bg="purple",fg="white",
                  activebackground="white",activeforeground="black")
        b5.place(x=500,y=390,width=450,height=100)
            
#############################################################################                
        def bmi():
            f44=Frame(bg="lightblue")
            f44.place(x=0,y=0,width=1000,height=1000)
            b33=Button(f44,text="<--",fg="black",bg="yellow",command=z)
            b33.place(x=10,y=600,width=30,height=30)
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


        b6=Button(f1,text="BMI calculator",font=("Fruits",30),bg="magenta",fg="white",
                  activebackground="white",activeforeground="black",command=bmi)
        b6.place(x=25,y=390,width=450,height=100)
        
       
def gymm():
    def enter():
        
        un2=Label(image=men)
        un2.place(x=70,y=0,width=800,height=700)

        b3=Button(text="BICEPS",bg="black",fg="white",font=30,activebackground="yellow",activeforeground="black",command=biceps)
        b3.place(x=330,y=140,width=280,height=30)

        b4=Button(text="TRICEPS",bg="black",fg="white",font=30,activebackground="yellow",activeforeground="black",command=triceps)
        b4.place(x=330,y=180,width=280,height=30)
        
        b5=Button(text="SHOULDERS",bg="black",fg="white",font=30,activebackground="yellow",activeforeground="black",command=shoulders)
        b5.place(x=330,y=220,width=280,height=30)

        b6=Button(text="LEGS",bg="black",fg="white",font=30,activebackground="yellow",activeforeground="black",command=legs)
        b6.place(x=330,y=260,width=280,height=30)
        
        b7=Button(text="ABS",bg="black",fg="white",font=30,activebackground="yellow",activeforeground="black",command=abs)
        b7.place(x=330,y=300,width=280,height=30)

        b8=Button(text="ARMS",bg="black",fg="white",font=30,activebackground="yellow",activeforeground="black",command=arms)
        b8.place(x=330,y=340,width=280,height=30)

        b9=Button(text="FOREARMS",bg="black",fg="white",font=30,activebackground="yellow",activeforeground="black",command=arms)
        b9.place(x=330,y=380,width=280,height=30)

        b10=Button(text="CHEST",bg="black",fg="white",font=30,activebackground="yellow",activeforeground="black",command=chest)
        b10.place(x=330,y=420,width=280,height=30)
        
        b11=Button(text="BACK",bg="black",fg="white",font=30,activebackground="yellow",activeforeground="black",command=back)
        b11.place(x=330,y=460,width=280,height=30)

        b12=Button(text="TRAPS",bg="black",fg="white",font=30,activebackground="yellow",activeforeground="black",command=traps)
        b12.place(x=330,y=500,width=280,height=30)

        b13=Button(text="BACK<--",bg="black",fg="white",font=30,activebackground="yellow",activeforeground="black",command=r)
        b13.place(x=120,y=540,width=80,height=20)


    def r():
       
        un1=Label(image=gy)
        un1.place(width=1000,height=700)     
        l1=Label(root,text="WELCOME TO GYM FITNESS",bg="black",fg="red",font=100)
        l1.place(x=210,y=150,width=580,height=30)
        b1=Button(text="WORKOUTS",font=100,bg="black",fg="white",activebackground="yellow",activeforeground="black",command=enter)    
        b1.place(x=385,y=350,width=200,height=40)
        b14=Button(text="BACK<--",bg="black",fg="white",font=30,activebackground="yellow",activeforeground="black",command=option)
        b14.place(x=220,y=520,width=80,height=20)
        
    r()
    def biceps():
        webbrowser.open("https://youtu.be/RgKGylWaQlg?si=Vhb5xQOF1Y2MWQAx")
    def abs():
        webbrowser.open("https://youtu.be/LbCL2NuK0E4?si=NkYsoqn3cSQ4_eOa")
    def chest():
        webbrowser.open("https://youtu.be/PNwIlDcIA4U?si=3gdx55B4KCYqioR1")
    def triceps():
        webbrowser.open("https://youtu.be/f7IVaCecc-I?si=1lMfv9ltMtFVCTuV")
    def legs():
        webbrowser.open("https://youtu.be/EZQMBYoFoRs?si=gveJMVSmVXJLO5mc")
    def shoulders():
        webbrowser.open("https://youtu.be/pdPRTHNq9II?si=eJt_c7e0XNKCnxDR")
    def traps():
        webbrowser.open("https://youtu.be/XHA1-eHEqBI?si=cTLTbEoeDo6fddk5")
    def arms():
        webbrowser.open("https://youtu.be/a9g4S_LZ0zA?si=9rndCQV0DFuHbYBm")
    def back():
        webbrowser.open("https://youtu.be/y1glgWYK9T4?si=F01VEZfTj8oxGQC0")

def homepage():
    root.config(bg="darkslategrey")
    un2=Label(image=img)
    un2.place(x=150,y=70,width=700,height=500)

    label=Label(root,text="WELCOME TO YOGA AND NUTRIENTS",bg="black",fg="yellow",font=200)
    label.place(x=150,y=70,width=700,height=50)
    bu=Button(root,text="ENTER LOGIN PAGE",command=b,font=100,bg="black",fg="white",activebackground="yellow",activeforeground="blue")
    bu.place(x=370,y=300)
homepage()

def option():
     un5=Label(image=opi)
     un5.place(y=0,width=1000,height=700)

     gb=Button(root,text="GYM",font=100,bg="black",fg="white",command=gymm)
     gb.place(x=200,y=250,width=600)
     fb=Button(root,text="YOGA & NUTRIENTS",font=100,bg="black",fg="white",command=z)
     fb.place(x=200,y=500,width=600)
     b15=Button(text="BACK<--",bg="black",fg="white",font=30,activebackground="yellow",activeforeground="black",command=b)
     b15.place(x=120,y=580,width=80,height=20)


root.mainloop()





