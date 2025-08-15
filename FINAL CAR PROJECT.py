import func#user defined modules
from datetime import date#to handle the booking slots
from prettytable import PrettyTable#to display the output in a uniform manner
import math
import random# for random otp generation
import smtplib#for email confirmationx
import tkinter as tk#for display of buttons

x=True
logged_in=False #variable to track the login status
while x:
    def login_or_create():
        global b
        choice = int(input('''1. Login\n2. Create new account\nEnter your choice (1/2): '''))
        if choice == 1:
            b = func.login()
            logged_in=True
        elif choice == 2:
            b = func.new_user()
            logged_in=True
        portal_button.config(state=tk.NORMAL) #enabling the portal option after logging in
        login_button.destroy()#destroys the login button after clicking on it


#seller portal of the program begins here
    def add_car(car_type):
        mycon = func.connect()
        mycur = mycon.cursor()

        if car_type == 'electric':
            table_name = 'electric_cars'
            code_limit = 100
        elif car_type == 'petrol':
            table_name = 'petrol_cars'
            code_limit = 200
        else:
            mycon.close()
            return

        q4 = "SELECT car_code FROM {}".format(table_name)
        mycur.execute(q4)
        mm = mycur.fetchall()
        xx1 = mm[-1][0]
        rcode = xx1 + 1

        if rcode > code_limit:
            print('Limit reached. Try again later.')
            mycon.close()
            return

        print('Enter Car details required:')
        name = input('Enter Car Name:')
        Category = input('Enter Car category:')
        mileage = int(input('Enter mileage:'))
        col = input('Enter colour:')
        pr = int(input('Enter Price:'))

        q1 = "INSERT INTO {} VALUES ({},'{}','{}',{},'{}',{},'{}')".format(table_name, rcode, name, Category, mileage,
                                                                           col, pr, 'available')
        mycur.execute(q1)
        mycon.commit()

        # Displaying the added record
        table0 = PrettyTable()
        table0.field_names = ["Car Code", "Car Name", "Car Category", "Mileage", "Color", "Price", "Status"]
        table0.add_row([rcode, name, Category, mileage, col, pr, 'available'])
        print(table0)

        print('This is your car code. Please note:', rcode)

        # Insert into seller table
        qu = "SET foreign_key_checks=0"
        mycur.execute(qu)
        q12 = "INSERT INTO seller(car_code, username, car_name) VALUES( {},'{}','{}') ".format(rcode, b, name)
        mycur.execute(q12)
        qe = "SET foreign_key_checks=1"
        mycur.execute(qe)

        mycon.commit()
        mycon.close()


    def edit_car_details(car_type):
        mycon = func.connect()
        mycur = mycon.cursor()

        if car_type == 'electric':
            table_name = 'electric_cars'#choosing table based on the type entered by user
        elif car_type == 'petrol':
            table_name = 'petrol_cars'
        else:
            return

        car_code = int(input('Enter car_code to be changed:'))
        q2 = "SELECT car_code FROM {} where car_code = {}".format(table_name,car_code)
        mycur.execute(q2)
        v = mycur.fetchall()

        for i in v:
            name = input('Enter Car Name:')
            Category = input('Enter Car category:')
            mileage = int(input('Enter mileage covered:'))
            col = input('Enter colour:')
            pr = int(input('Enter Price:'))

            q3= "update {} set Car_name='{}', Car_category='{}',mileage={},Colour='{}',price={} where car_code='{}'".format(
                table_name,name,Category,mileage,col,pr,car_code)
            mycur.execute(q3)

            print('Changes saved.')

        mycon.commit()
        mycon.close()


    def remove_car(car_type):
        mycon = func.connect()
        mycur = mycon.cursor()

        if car_type == 'electric':
            table_name = 'electric_cars'
        elif car_type == 'petrol':
            table_name = 'petrol_cars'
        else:
            return

        car_code = int(input('Enter Car code:'))
        qu = "SET foreign_key_checks=0"
        mycur.execute(qu)
        q3 = "delete from {} where car_code={}".format(table_name, car_code)
        mycur.execute(q3)
        q33 = "delete from seller where car_code={}".format(car_code)
        mycur.exceute(q33)
        qe = "SET foreign_key_checks=1"
        mycur.execute(qe)

        print('selected car has been removed')

        mycon.commit()
        mycon.close()


    def show_my_cars():
        mycon = func.connect()
        mycur = mycon.cursor()
        from prettytable import PrettyTable #displaying in tabular form

        print("My cars")
        dispquery= "select * from seller where username='{}'".format(b)
        mycur.execute(dispquery)
        disprecord = mycur.fetchall()
        mycon.commit()
        mycon.close()

        table = PrettyTable()
        table.field_names = [i[0] for i in mycur.description]

        for rec in disprecord:
            table.add_row(rec)

        print(table)
    def exit_seller():
        print('thankyou')

#assigning above functions to tkinter button widgets using tk.Button()
    def show_seller_portal():

        root = tk.Tk()
        root.title("Car Rental Program")
        # adjusting display window according to screen
        window_width = 600
        window_height = 600

        x_position = (1920 - window_width) // 2
        y_position = (1080 - window_height) // 2
        root.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")
         #creation of buttons for the seller portal

        add_electric_car = tk.Button(root, text="Add Electric Car",
                                            command=lambda: add_car('electric'),bg='#001F3F', fg='#000080',font=('Helvetica', 18))
        add_electric_car.pack(pady=10)

        add_petrol_car = tk.Button(root, text="Add Petrol Car",
                                          command=lambda: add_car('petrol'),bg='#001F3F', fg='#000080',font=('Helvetica', 18))
        add_petrol_car.pack(pady=10)

        edit_electric_car = tk.Button(root, text="Edit Electric Car Details ",
                                             command=lambda: edit_car_details('electric'),bg='#001F3F', fg='#000080',font=('Helvetica', 20))
        edit_electric_car.pack(pady=10)

        edit_petrol_car = tk.Button(root, text="Edit Petrol Car Details",
                                    command=lambda: edit_car_details('petrol'),bg='#192841', fg='#000080',font=('Helvetica', 20))
        edit_petrol_car.pack(pady=10)

        remove_electric_car = tk.Button(root, text="Remove Electric Car",
                                               command=lambda: remove_car('electric'),bg='#000080', fg='#000080',font=('Helvetica', 20))
        remove_electric_car.pack(pady=10)

        remove_petrol_car = tk.Button(root, text="Remove Petrol Car",
                                             command=lambda: remove_car('petrol'),bg='#000080', fg='#000080',font=('Helvetica', 20))
        remove_petrol_car.pack(pady=10)

        show_my_cars_button = tk.Button(root, text="Show My Cars", command=show_my_cars,bg='#000080', fg='#000080',font=('Helvetica', 18))
        show_my_cars_button.pack(pady=10)

        exit_button = tk.Button(root, text="Exit", command=root.destroy,bg='#000080', fg='#000080',font=('Helvetica', 18))
        exit_button.pack(pady=10)
    #rentee portal starts from here
    def car_catalogue():
        ask_ctg0 = int(input('''1.Electric\n2.Petrol\nEnter your choice (1/2):'''))
        mycon = func.connect()
        mycur = mycon.cursor()
        if ask_ctg0 == 1:
            print('''Electric car categories:
            1.Sedan
            2.Sport
            3.SUV
            4.Pickup Truck
            5.Compact car''')
            ask_ctg1 = input("enter category of car:")
            print("electric car catalogue")
            dispquery = "select * from electric_cars where car_category='{}'".format(ask_ctg1)
            mycur.execute(dispquery)
            disprecord = mycur.fetchall()
            mycon.commit()
            mycon.close()
            table1= PrettyTable()
            table1.field_names = [i[0] for i in mycur.description]  # to print the column headings
            # to print the records
            for rec in disprecord:
                table1.add_row(rec)
            print(table1)
        if ask_ctg0 == 2:
            print('''Petrol Car categories:
                        1.Sedan
                        2.Sport
                        3.Hatchback
                        4.SUV
                        5.Pickup Truck
                        6.Compact car
                        7.Convertable Car''')
            ask_ctg1 = input("enter category of car:")
            print("petrol car catalogue")
            dispquery = "select * from petrol_cars where car_category='{}'".format(ask_ctg1)
            mycur.execute(dispquery)
            disprecord = mycur.fetchall()
            mycon.commit()
            mycon.close()
            table1 = PrettyTable()
            table1.field_names = [i[0] for i in mycur.description]  # to print the column headings
            # to print the records
            for rec in disprecord:
                table1.add_row(rec)
            print(table1)
        if ask_ctg0 != 1 and ask_ctg0 != 2:
            print('Please Enter Valid choice')

    def book_car():
         print('''Which type car would you like to book:
        1.Electric (30% DISCOUNT)
        2.Petrol
        (1/2)''')
         h = int(input('Enter Type:'))
         if h == 1:
             mycon = func.connect()
             mycur = mycon.cursor()
             q20 = 'select * from electric_cars'
             mycur.execute(q20)
             mm = mycur.fetchall()
             while True:
                 rcode = int(input('Enter car_code of the car you would like to book:'))
                 if rcode > 100:
                     print('Wrong Car_code,Try Again')
                 else:
                     for i in mm:
                         for j in i:
                             if j == rcode:
                                 if i[-1] == 'available':
                                     while True:
                                         print('PICK UP DATE')
                                         year = int(input('Enter a year:'))
                                         month = int(input('Enter a month:'))
                                         day = int(input('Enter a day:'))
                                         date1 = date(year, month, day)
                                         date11 = date1.strftime('%Y-%m-%d')
                                         print('Pick up date:', date1)
                                         print('DROP DATE')
                                         year = int(input('Enter a year:'))
                                         month = int(input('Enter a month:'))
                                         day = int(input('Enter a day:'))
                                         date2 = date(year, month, day)
                                         date22 = date2.strftime('%Y-%m-%d')
                                         print('Drop date:', date2)
                                         d = date.today()
                                         # if date entered is before current date, asks user to enter valid date
                                         if d > date1 or date2 < date1:
                                             print('Error, enter valid date.')
                                             continue
                                         else:
                                             oi = (date2 - date1).days
                                             print('The total number of days will be:', oi)
                                         q21 = 'select car_name,price from electric_cars where car_code={}'.format(
                                             rcode)
                                         mycur.execute(q21)
                                         mm1 = mycur.fetchall()
                                         price = mm1[0][1]
                                         pricenew=.3*price
                                         price=price-pricenew
                                         name = mm1[0][0]
                                         print('Total price after discount:', price * oi)
                                         qu = "set foreign_key_checks=0"
                                         mycur.execute(qu)
                                         q13 = 'insert into rentee (car_code,username,car_name,pickupdate,dropdate) values' \
                                               '( {},"{}","{}",\'{}\',\'{}\')'.format(
                                             rcode, b, name, date1.strftime('%Y-%m-%d'), date2.strftime('%Y-%m-%d'))
                                         mycur.execute(q13)
                                         # Displaying the added record
                                         print("YOUR BOOKING DETAILS:")
                                         table0 = PrettyTable()
                                         table0.field_names = ["Car Code", "Username", "Car Name", "Pickup date",
                                                               "Drop Date"]
                                         table0.add_row([rcode,b,name,date1.strftime('%Y-%m-%d') , date2.strftime('%Y-%m-%d')])
                                         print(table0)
                                         q14 = 'update electric_cars set car_status="unavailable" where car_code="{}" '.format(
                                             rcode)
                                         mycur.execute(q14)
                                         qe = "set foreign_key_checks=1"
                                         mycur.execute(qe)
                                         mycon.commit()
                                         func.otp()

                                         break
                                 else:
                                     print('Car Unavailable,Please choose another.')
                 break
         if h == 2:
             mycon = func.connect()
             mycur = mycon.cursor()
             q20 = 'select * from petrol_cars'
             mycur.execute(q20)
             mm = mycur.fetchall()
             while True:
                 rcode = int(input('Enter car_code of the car you would like to book:'))
                 if rcode < 100 or rcode > 200:
                     print('Wrong Car_code,Try Again')
                 else:
                     for i in mm:
                         for j in i:
                             if j == rcode:
                                 if i[-1] == 'available':
                                     while True:
                                         print('PICK UP DATE')
                                         year = int(input('Enter a year:'))
                                         month = int(input('Enter a month:'))
                                         day = int(input('Enter a day:'))
                                         date1 = date(year, month, day)
                                         date11 = date1.strftime('%Y-%m-%d')
                                         print('Pick up date:', date1)
                                         print('DROP DATE')
                                         year = int(input('Enter a year:'))
                                         month = int(input('Enter a month:'))
                                         day = int(input('Enter a day:'))
                                         date2 = date(year, month, day)
                                         date22 = date2.strftime('%Y-%m-%d')
                                         print('Drop date:1', date2)
                                         d = date.today()
                                         # if date entered is before current date, asks user to enter valid date
                                         if d > date1 or date2 < date1:
                                             print('Error, enter valid date.')
                                             continue
                                         else:
                                             oi = (date2 - date1).days
                                             print('The total number of days will be:', oi)
                                         q21 = 'select car_name,Price from petrol_cars where car_code={}'.format(rcode)
                                         mycur.execute(q21)
                                         mm1 = mycur.fetchall()
                                         price = mm1[0][1]
                                         name = mm1[0][0]
                                         print('Total price:', price * oi)
                                         qu = "set foreign_key_checks=0"
                                         mycur.execute(qu)
                                         q13 = 'insert into rentee (car_code,username,car_name,pickupdate,dropdate) values' \
                                               '( {},"{}","{}",\'{}\',\'{}\')'.format(
                                             rcode, b, name, date1.strftime('%Y-%m-%d'), date2.strftime('%Y-%m-%d'))
                                         mycur.execute(q13)
                                         # Displaying the added record
                                         print("YOUR BOOKING DETAILS:")
                                         table0 = PrettyTable()
                                         table0.field_names = ["Car Code", "Username", "Car Name", "Pickup date",
                                                               "Drop Date"]
                                         table0.add_row([rcode, b, name, date1.strftime('%Y-%m-%d'), date2.strftime('%Y-%m-%d')])
                                         print(table0)
                                         q14 = 'update petrol_cars set car_status="unavailable" where car_code="{}" '.format(
                                             rcode)
                                         mycur.execute(q14)
                                         qe = "set foreign_key_checks=1"
                                         mycur.execute(qe)
                                         mycon.commit()
                                         func.otp()
                                         mycur.execute(q1)
                                         mycon.commit()
                                         break
                                 else:
                                     print('Car Unavailable,Please choose another.')
                                     pass
                 break


    def cancel_booking():
        mycon = func.connect()
        mycur = mycon.cursor()
        u = input('Enter Username:')

        # Check if the username exists
        check_user_query = "SELECT COUNT(*) FROM rentee WHERE username = '{}'".format(u)
        mycur.execute(check_user_query)
        user_exists = mycur.fetchone()[0]

        if user_exists == 0:
            print("Username does not exist. Please enter a valid username.")
            mycon.close()
            return
        o = "select car_code from rentee where username='{}'".format(u)
        mycur.execute(o)
        v = mycur.fetchall()
        rcode = v[0][0]
        while True:
            if rcode < 100:
                func.otp()
                q2 = "select * from electric_cars where car_code = {}; ".format(rcode)
                mycur.execute(q2)
                v = mycur.fetchall()
                table1=PrettyTable()
                table1.field_names=[i[0] for i in mycur.description] #column headings
                print('car cancelled:')
                for rec in v:
                    table1.add_row(rec)
                print(table1)

                qw = "set foreign_key_checks=0"
                q14 = 'update electric_cars set car_status="available" where car_code={} '.format(rcode)
                q15='delete from rentee where car_code={}'.format(rcode)
                qe = "set foreign_key_checks=1"
                mycur.execute(qw)
                mycur.execute(q14)
                mycur.execute(q15)
                mycur.execute(qe)
                break
            if rcode > 100 or rcode < 200:
                func.otp()
                q2 = "select * from petrol_cars where car_code = '{}'; ".format(rcode)
                mycur.execute(q2)
                v = mycur.fetchall()
                print('Car cancelled:', '\n', v)
                qw = "set foreign_key_checks=0"
                q14 = 'update petrol_cars set car_status="available" where car_code={} '.format(rcode)
                q15='delete from rentee where car_code={}'.format(rcode)
                qe = "set foreign_key_checks=1"
                mycur.execute(qw)
                mycur.execute(q14)
                mycur.execute(q15)
                mycur.execute(qe)
                break
        mycon.commit()
        mycon.close()
        print('Cancellation done.')

    def exit():
        print('Thankyou.')


    def show_rentee_portal():# entry to the rentee portal with the options
        root = tk.Tk()
        root.title("Car Rental Program")
        # adjusting display window according to screen
        window_width = 600
        window_height = 400

        x_position = (1920 - window_width) // 2
        y_position = (1080 - window_height) // 2
        root.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")



        car_catalogue_button = tk.Button(root, text="Car Catalogue", command=lambda: car_catalogue(),bg='#000080', fg='#000080',font=('Helvetica', 18))
        car_catalogue_button.pack(pady=10)

        book_car_button = tk.Button(root, text="Book a Car", command=lambda: book_car(),bg='#000080', fg='#000080',font=('Helvetica',18))
        book_car_button.pack(pady=10)

        cancel_booking_button = tk.Button(root, text="Cancel Booking",
                                          command=lambda: cancel_booking(),bg='#000080', fg='#000080',font=('Helvetica',18))
        cancel_booking_button.pack(pady=10)

        exit_button = tk.Button(root, text="Exit", command=root.destroy,bg='#000080', fg='#000080',font=('Helvetica',18))#to break out of the loop
        exit_button.pack(pady=10)
       #when exit is clicked the window closes



    def show_tkinter_portal_options():

            #display
            root = tk.Tk()
            root.title("Car Rental Program")
            # adjusting display window according to screen
            window_width = 600
            window_height =200

            x_position = (1920 - window_width) // 2
            y_position = (1080 - window_height) // 2
            root.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")

            seller_button = tk.Button(root, text="Seller", command=show_seller_portal,bg='#000080', fg='#000080',font=('Helvetica', 20))
            seller_button.pack(pady=10)

            rentee_button = tk.Button(root, text="Rentee", command=show_rentee_portal,bg='#000080', fg='#000080',font=('Helvetica', 20))
            rentee_button.pack(pady=10)

            logout_button=tk.Button(root, text="Logout",command=root.destroy,bg='#000080', fg='#000080',font=('Helvetica', 20))
            logout_button.pack(pady=10)
            root1.destroy()
            #the portal window gets destroyed



    root1 = tk.Tk()
    root1.title("Car Rental Program")
    # adjusting display window according to screen
    window_width = 700
    window_height = 250

    x_position = (1920 - window_width) // 2
    y_position = (1080 - window_height) // 2
    root1.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")#formatting string form



    login_button = tk.Button(root1, text="Login / Create Account", command=login_or_create, padx=40, pady=20,bg='#74b4cf', fg='#000080',font=('Helvetica', 20))
    login_button.pack(pady=20)

    portal_button = tk.Button(root1, text="Portal Options", command=show_tkinter_portal_options, padx=40, pady=20,state=tk.DISABLED,bg='#74b4cf', fg='#000080',
                              font=('Helvetica', 20))

    #portal button is disabled until log in
    portal_button.pack(pady=20)

    # Start the Tkinter event loop
    root1.mainloop()
