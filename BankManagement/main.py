import json
import random
import string
from pathlib import Path

class Bank:
    database = "data.json"
    data = []
    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("No such File exists!")
    except Exception as err:
        print(f"An error occured as {err}")

    @classmethod
    def __update(cls):
        with open(cls.database, "w") as fs:
            json.dump(cls.data, fs, indent=4)

    @classmethod
    def __accountGenerate(cls):
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits, k=3)
        spchar = random.choices("!@#$%^&*", k=1)
        id = alpha + num + spchar
        random.shuffle(id)
        return "".join(id)
        
    def createAccount(self):
        info = {
            "Name" : input("Tell your name : "),
            "Age" : int(input("Tell your age : ")),
            "E-mail" : input("Tell your email : "),
            "PIN" : int(input("Tell 4 digit PIN number : ")),
            "Account No." : Bank.__accountGenerate(),
            "Balance" : 0

        }
        
        if info["Age"] < 18 or len(str(info["PIN"])) != 4:
            print("YOU ARE NOT ELIGIBLE TO CREATE AN ACCOUNT")
        else:
            print("ACCOUNT HAS BEEN CREATED SUCCESSFULLY")
            for i in info:
                print(f"{i} : {info[i]}")
            print("PLEASE NOTE DOWN YOUR ACCOUNT NUMBER")
            Bank.data.append(info)
            Bank.__update()

    def depositMoney(self):
        accnumber = input("Tell your account no. : ")
        pin = int(input("Tell your PIN no. : "))

        userdata = [i for i in Bank.data if i['Account No.'] == accnumber and i['PIN'] == pin]

        if not userdata:
            print("NO DATA FOUND!")
            return
        amount = int(input("How much do you want to deposit? "))
        
        if amount > 10000:
            print("Sorry! You can't deposit money more than 10000")
        elif amount <= 0:
            print("Sorry! Invalid deposit amount")
        else:
            userdata[0]['Balance'] += amount
            Bank.__update()
            print("MONEY DEPOSITED SUCCESSFULLY!")
            print(f"Your current Balance is : {userdata[0]['Balance']}")

    def withdrawMoney(self):
        accnumber = input("Tell your account no. : ")
        pin = int(input("Tell your PIN no. : "))

        userdata = [i for i in Bank.data if i['Account No.'] == accnumber and i['PIN'] == pin]

        if not userdata:
            print("NO DATA FOUND!")
            return
        amount = int(input("How much do you want to withdraw? "))

        if amount > userdata[0]['Balance']:
            print("Sorry! You can't withdraw money more than your current Balance")
        elif amount <= 0:
            print("Sorry! Invalid withdraw amount")
        else:
            userdata[0]['Balance'] -= amount
            Bank.__update()
            print("MONEY WITHDRAWN SUCCESSFULLY!")
            print(f"Your current Balance is : {userdata[0]['Balance']}")

    def showDetails(self):
        accnumber = input("Tell your account no. : ")
        pin = int(input("Tell your PIN no. : "))
    
        userdata = [i for i in Bank.data if i['Account No.'] == accnumber and i['PIN'] == pin]

        if not userdata:
            print("NO DATA FOUND!")
            return
        
        print("\n----- YOUR DETAILS -----\n")
        for i in userdata[0]:
            print(f"{i:<12} : {userdata[0][i]}")
        
    def updateDetails(self):
        accnumber = input("Tell your account no. : ")
        pin = int(input("Tell your PIN no. : "))
    
        userdata = [i for i in Bank.data if i['Account No.'] == accnumber and i['PIN'] == pin]

        if not userdata:
            print("NO DATA FOUND!")
            return
        print("\n--- FILL THE DETAILS YOU WANT TO CHANGE OR PRESS ENTER FOR NO CHANGE ---\n")
        newinfo = {
            "Name" : input("Tell your name : "),
            "E-mail" : input("Tell your email : "),
            "PIN" : input("Tell 4 digit PIN number : ")
        }

        if newinfo['Name'] == "":
            newinfo['Name'] = userdata[0]['Name']
        if newinfo['E-mail'] == "":
            newinfo['E-mail'] = userdata[0]['E-mail']
        if newinfo['PIN'] == "":
            newinfo['PIN'] = userdata[0]['PIN']

        newinfo['Age'] = userdata[0]['Age']
        newinfo['Account No.'] = userdata[0]['Account No.']
        newinfo['Balance'] = userdata[0]['Balance']

        if type(newinfo['PIN']) == str:
            newinfo['PIN'] = int(newinfo['PIN'])

        for i in newinfo:
            if newinfo[i] == userdata[0][i]:
                continue
            else:
                userdata[0][i] = newinfo[i]

        Bank.__update()
        print("DETAILS UPDATED SUCCESSFULLY!")

    def deleteAccount(self):
        accnumber = input("Tell your account no. : ")
        pin = int(input("Tell your PIN no. : "))
    
        userdata = [i for i in Bank.data if i['Account No.'] == accnumber and i['PIN'] == pin]

        if not userdata:
            print("NO DATA FOUND!")
            return
        
        check = input("Do you really want to delete your account? (Y/N) : ")
        if check.lower() == "n":
            return
        else:
            index = Bank.data.index(userdata[0])
            Bank.data.pop(index)
            print("ACCOUNT DELETED SUCCESSFULLY!")
            Bank.__update()
            
user = Bank()

while True:
    print("\nPress 1 for Creating an Account")
    print("Press 2 for Depositing money in the Bank")
    print("Press 3 for Withdraw the money")
    print("Press 4 for Details")
    print("Press 5 for Updating the Details")
    print("Press 6 for Deleting the Account")
    print("Press 0 for Exit\n")

    res = int(input("Tell your response : "))

    if res == 1:
        user.createAccount()

    if res == 2:
        user.depositMoney()

    if res == 3:
        user.withdrawMoney()

    if res == 4:
        user.showDetails()

    if res == 5:
        user.updateDetails()

    if res == 6:
        user.deleteAccount()

    if res == 0:
        print("THANK YOU FOR USING OUR SERVICES!")
        break