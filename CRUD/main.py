import os
from pathlib import Path


def readFileAndFolder():
    path = Path('')
    items = list(path.glob("*"))
    for i, items in enumerate(items):
        print(f"{i+1} : {items}")


def createFile():
    try:
        readFileAndFolder()
        name = input("Type the name for the file : ")
        p = Path(name)
        if not p.exists():
            with open(p, "w") as fs: 
                data = input("Write data here : ")
                fs.write(data)
            print("FILE CREATED SUCCESSFULLY!")
        else:
            print("File already exists.")
    except Exception as err:
        print(f"An error occured as {err}")

def readFile():
    try:
        readFileAndFolder()
        name = input("Type the name of the file to read : ")
        p = Path(name)
        if p.exists() and p.is_file():
            with open(p, "r") as fs:
                data = fs.read()
                print(data)
            print("FILE READ SUCCESSFULLY!")
        else:
            print("File does not exists.")
    except Exception as err:
        print(f"An error occured as {err}")

def updateFile():
    try:    
        readFileAndFolder()
        name = input("Tell which file you want to update : ")
        p = Path(name)
        if p.exists() and p.is_file():

            print("press 1 to rename the file : ")
            print("press 2 to overwrite the existing data : ")
            print("press 3 to appending data to the file : ")

            res = int(input("Tell me your response."))
            if res == 1:
                name2 = input("Tell me what you want to rename : ")
                p2 = Path(name2) 
                p.rename(p2)
                print("RENAMED SUCCESSFULLY")

            if res == 2:
                with open(p, "w") as fs:
                    data = input("Write here what you want to overwrite : ")
                    fs.write(data)
                print("DATA IN FILE OVERWRITTEN SUCCESSFULLY")

            if res == 3:
                with open(p, "a") as fs:
                    data = input("Append data in file : ")
                    fs.write(" "+data)
                print("DATA IN FILE APPENDED SUCCESSFULLY")
        else:
            print("File does not exists.")
    except Exception as err:
        print(f"An error occured as {err}")


def deleteFile():
    try:
        readFileAndFolder()
        name = input("Tell the name of the file to delete : ")
        p = Path(name)
        if p.exists() and p.is_file():
            os.remove(p)
            print("FILE DELETED SUCCESSFULLY!")
        else:
            print("NO such file exists!")
    except Exception as err:
        print(f"An error occured as {err}")

while True:
    print("press 1 to Create a file.")
    print("press 2 to Read a file.")
    print("press 3 to Update a file.")
    print("press 4 to Delete a file.")
    print("press 0 to Exit.")

    res = int(input("Enter your response : "))

    if res == 1:
        createFile()

    if res == 2:
        readFile()

    if res == 3:
        updateFile()

    if res == 4:
        deleteFile()

    if res == 0:
        print("Exiting the program.")
        break