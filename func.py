import mysql.connector as mc
import math
import random
import smtplib
def connect():
    mycon = mc.connect(host='localhost', user='root', password='', database='kad_cars')
    if mycon.is_connected() == False:
        print('Connection Unsuccessful')
    else:
        return mycon

def otp():
    digits = "0123456789"
    OTP = ""
    for i in range(6):
        # generating a 6 digit OTP using random module
        OTP += digits[math.floor(random.random() * 10)]
    otp = OTP + " is your OTP"
    print(otp)
    msg = otp
    s = smtplib.SMTP('smtp.gmail.com', 587)
    s.starttls()
    s.login("", '') #add a email here to send otp from, along w a security pin from settings
    # inputting email id
    email1 = input('Enter your email id:')
    s.sendmail('', email1, msg) #email
    verified = False
    for i in range(3):
        a = input("Enter Your OTP >>: ")
        if a == OTP:
            print("Verified")
            verified = True
            break
        else:
            print("Please Check your OTP again")
    if not verified:
        print("Failed to verify OTP. Cancelling operation.")
        s.quit()  # Close the SMTP connection if verification fails
        return
    s.quit()
def login():
    try:
        mycon = connect()
        mycur = mycon.cursor()
        b = input('Enter username:')
        c = input('Enter password:')
        q1 = 'select * from users'
        mycur.execute(q1)
        a = mycur.fetchall()
        c1 = 0
        for i in a:
            if i[0] == b and i[1] == c:
              print('You are succesfully logged in.')
              c1=c1+1
        if c1==0:
            print('Wrong username, Try again.')
            login()
        mycon.commit()
        mycon.close()
        return b
    except:
        print('Error:')

def new_user():
    d = True
    while d:
        try:
            mycon = connect()
            mycur = mycon.cursor()
            b= input('Enter Username:')
            f= input('Enter Password:')
            q2 = ('insert into users values("{}","{}")').format(b, f)
            mycur.execute(q2)
            mycon.commit()
            mycon.close()
            d = False
            print('User Created.')
            return b
        except:
            print('User already exists')
