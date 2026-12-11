import json
import string
import random
from pathlib import Path





class Bank:
    database = 'data.json'
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("no such file or data")
    except Exception as err:
        print(f"error thes code are {err}")

    
    @classmethod  
    def __update(cls):
     with open(cls.database,'w') as fs:
         fs.write(json.dumps(Bank.data))
          



    def create_account(self):
        info = {
            "name": input("Enter your name: "),
            "age": int(input("Enter your age: ")),
            "adderres": input("Enter your address: "),
            "pin": input("Enter your 4-digit pin: "),
            "account": random.randint(100000, 999999),
            "blance": 0
        }
        if info["age"] <=18  or  len(str(info["pin"])) != 4:
            print("you are cannot be account create ") 

        else:
            print("your account is created successful !!!!!!")
            for i in info:
                print(f"{i} : {info[i]}")
            print("please note your account number { ..... }")

         #   Bank.data.append(info)
          #  Bank.__update()

            Bank.data.append(info)
            print(Bank.data)

            Bank.__update()


user = Bank()


print("press 1 for creating an acount : ")
print("press 2 for deposititing the mony")
print("press 3 for withrow the mony")
print("press 4 for datails")
print("press 5 for update the datails ")
print("press 6 for deleting your acount ")


chack = int(input("enter your choese :  "))

if chack == 1:
    user.create_account()