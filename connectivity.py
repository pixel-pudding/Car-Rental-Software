import random
import mysql.connector as mc
import func

mycon = mc.connect(host='localhost', user='root', password='', database='kad_cars')

if not mycon.is_connected():
    print('Connection Unsuccessful')
else:
    mycur = mycon.cursor()

    # Create tables if they don't exist
    q1 = "CREATE TABLE IF NOT EXISTS users (Username VARCHAR(100) NOT NULL UNIQUE, Password VARCHAR(100) NOT NULL)"
    mycur.execute(q1)

    q2 = '''CREATE TABLE IF NOT EXISTS Electric_cars (
        car_code INT AUTO_INCREMENT PRIMARY KEY,
        Car_name VARCHAR(30) NOT NULL,
        Car_category VARCHAR(20),
        Mileage INT,
        Colour VARCHAR(10),
        Price INT,
        car_status VARCHAR(100) DEFAULT 'available')'''
    mycur.execute(q2)

    q3 = '''CREATE TABLE IF NOT EXISTS Petrol_cars (
        car_code INT AUTO_INCREMENT PRIMARY KEY,
        Car_name VARCHAR(30) NOT NULL,
        Car_category VARCHAR(20),
        Mileage INT,
        Colour VARCHAR(10),
        Price INT,
        car_status VARCHAR(100) DEFAULT 'available') AUTO_INCREMENT=101'''
    mycur.execute(q3)

    car_cost_list = [10000, 10500, 11000, 11500, 12000, 12500,
                     13000, 13500, 14000, 14500, 15000, 15500, 16000, 16500, 17000, 17500, 18000, 18500,
                     19000, 19500, 20000, 20500, 21000, 21500, 22000, 22500, 23000, 23500, 24000, 24500,
                     25000, 25500, 26000, 26500, 27000, 27500, 28000, 28500, 29000, 29500, 30000, 30500,
                     31000, 31500, 32000, 32500, 33000, 33500, 34000, 34500, 35000, 35500, 36000, 36500,
                     37000, 37500, 38000, 38500, 39000, 39500, 40000, 40500, 41000, 41500, 42000, 42500,
                     43000, 43500, 44000, 44500, 45000, 45500, 46000, 46500, 47000, 47500, 48000, 48500,
                     49000, 49500, 50000, 50500, 51000, 51500, 52000, 52500, 53000, 53500, 54000, 54500,
                     55000, 55500, 56000, 56500, 57000, 57500, 58000, 58500, 59000, 59500]

    carpetrol = [
        "Toyota Camry", "Ford Mustang", "Chevrolet Corvette", "Nissan Altima", "BMW 3 Series", "Honda Civic",
        "Audi A4", "Mazda MX-5", "Volkswagen Golf", "Jeep Wrangler", "Lexus RX", "Subaru Outback", "Kia Optima",
        "Hyundai Sonata", "Acura MDX", "Dodge Charger", "Buick Regal", "Jaguar F-PACE", "Chrysler 300", "GMC Sierra",
        "Ram 1500", "Chevrolet Silverado", "Honda Fit", "Kia Soul", "Mitsubishi Mirage", "Nissan Sentra",
        "Subaru Impreza", "BMW 3 Series", "Audi A8", "BMW 5 Series", "Cadillac CTS", "Dodge Dart", "Ford Focus",
        "Hyundai Elantra", "Infiniti Q50", "Jaguar XE", "Lexus IS", "Mazda3", "Nissan Maxima", "Toyota Avalon",
        "Volkswagen Jetta", "Audi Q3", "Buick Verano", "Cadillac ATS", "Chevrolet Malibu", "Dodge Challenger",
        "Ford Fusion", "Toyota Corolla", "Honda Accord", "Subaru Legacy"
    ]

    carelectric = [
        "Tesla Model 3", "Nissan Leaf", "Chevrolet Bolt", "BMW i3", "Ford Mustang Mach-E", "Kia Soul EV",
        "Audi e-tron", "Hyundai Kona Electric", "Jaguar I-PACE", "Porsche Taycan", "Volkswagen ID.4", "Tesla Model Y",
        "Rivian R1T", "Lucid Air", "Ford F-150 Lightning", "Mercedes-Benz EQS", "Polestar 2", "Rivian R1S", "Kia EV6",
        "Audi Q4 e-tron", "Hyundai Ioniq 5", "Chevrolet Spark EV", "Fiat 500e", "Kia Niro EV", "Mini Cooper SE",
        "Nissan Ariya", "Volkswagen ID.3", "Volvo XC40 Recharge", "BMW i4", "Mullen Five", "Cadillac Lyriq",
        "Mercedes-Benz EQC", "Porsche Macan EV", "Rivian R2S", "Tesla Roadster", "Jaguar XJ", "Chevrolet Silverado Electric",
        "GMC Hummer EV", "Nikola Badger", "Tesla Cybertruck", "Lordstown Endurance", "Bollinger B1", "Canoo", "CyberLandr",
        "Fisker Ocean", "Rivian R2T", "Tesla Model S Plaid", "Xpeng P7", "Porsche Taycan Cross Turismo",
        "Mercedes-Benz EQG SUV"
    ]

    colours = ['red', 'black', 'green', 'white', 'blue', 'yellow']
    mileage = [10, 11, 12, 13, 14, 15]

    # Insert Petrol Cars into Petrol_cars table
    for i in range(len(carpetrol)):
        car_name = carpetrol[i]

        if i in [1, 4, 5, 6, 7, 11, 13, 14, 15, 16, 17, 19, 26, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 40, 41, 42, 43, 44, 45, 47, 48, 49]:
            car_category = 'Sedan'
        elif i in [2, 3, 46]:
            car_category = 'Sport'
        elif i in [9, 23]:
            car_category = 'Hatchback'
        elif i in [10, 18, 24, 39, 50]:
            car_category = 'SUV'
        elif i in [12, 20, 21, 22]:
            car_category = 'Pickup Truck'
        elif i in [24, 25, 27, 38]:
            car_category = 'Compact Car'
        elif i in [8]:
            car_category = 'Convertible Car'
        else:
            car_category = 'Other'  # Default category for any other cases

        colour = colours[i % len(colours)]
        car_mileage = mileage[i % len(mileage)]

        query = '''INSERT INTO Petrol_cars (Car_name, Car_category, Mileage, Colour, Price)
                           VALUES ('{}', '{}', {}, '{}', {})'''.format(car_name, car_category, car_mileage, colour, car_cost_list[i])
        mycur.execute(query)

        # Insert Electric Cars into Electric_cars table
    for i in range(len(carelectric)):
        car_name = carelectric[i]

        if i in [10, 14, 16, 29, 32, 36, 48, 50]:
            car_category = 'Sedan'
        elif i in [35,47]:
            car_category = 'Sport'
        elif i in [5, 7, 8, 9, 11, 12, 17, 18, 19, 20, 21, 26, 28, 31, 33]:
            car_category = 'SUV'
        elif i in [13, 15, 30, 34, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 49]:
            car_category = 'Pickup Truck'
        elif i in [1, 2, 3, 4, 6, 22, 23, 25, 27]:
            car_category = 'Compact Car'
        else:
            car_category = 'Other'  # Default category for any other cases
        colour = colours[i % len(colours)]
        car_mileage = mileage[i % len(mileage)]

        query = '''INSERT INTO Electric_cars (Car_name, Car_category, Mileage, Colour, Price)
                           VALUES ('{}', '{}', {}, '{}', {})'''.format(car_name, car_category, car_mileage, colour,
                                                                            car_cost_list[i])
        mycur.execute(query)



    q11='''create table if not exists seller(car_code INT primary key,username VARCHAR(100) NOT NULL,car_name VARCHAR(100) NOT NULL, FOREIGN KEY(car_code) references electric_cars(car_code),FOREIGN KEY(car_code) references petrol_cars(car_code))'''
    mycur.execute(q11)
    q12='''create table if not exists rentee(car_code INT primary key,username VARCHAR(100) NOT NULL,car_name VARCHAR(100) NOT NULL ,pickupdate DATE NOT NULL , dropdate DATE NOT NULL , FOREIGN KEY(car_code) references electric_cars(car_code),FOREIGN KEY(car_code) references petrol_cars(car_code))'''
    mycur.execute(q12)
    # Commit the changes to the database
    mycon.commit()
    print('done')
    # Close the database connection
    mycon.close()
    print('populated with data')
