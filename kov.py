import os


def file_writer():
    filename = input("ENTER FILE NAME: ")
    filename = filename + ".txt"
    write = input()
    try: 
        with open(filename,"a") as file:
        
            file.write(write)
    except FileExistsError:
        print("the file you wish with write does not exist")
        


def read_file():

    filename = input("ENTER FILE NAME: ")
    filename = filename + ".txt"

    with open(filename,"r") as file:
        print("saved data")
        print(file.read())

def file_locator ():
    print("do not forget to put the type of file it is for example, .png ; .txt")
    path = input("file name: ")

    if os.path.exists(path):
        print("file found at:",os.path.abspath(path))
    else:
        print("file not found")
    

def new_file():
   
    filename = input("ENTER FILE NAME: ")
    filename = filename + ".txt"

    try: 
        write = input()
        with open(filename,"x") as file:
           file.write(write)

    except FileExistsError:
        print("file exists enter new name")



print("HELLO WELCOME TO AWRITER")
print("WHAT DO YOU WANT TO DO TODAY:")
print("1.CREATE A NEW FILE\n2.EDIT A FILE\n3.READ A FILE\n4.LOCATE A HIDDEN FILE\n5.EXIT")

while True:
    try: 
        option = input("enter an option: ")
        if option == "1":
            new_file()
        elif option =="2":
            file_writer()
        elif option == "3":
            read_file()
        elif option == "4":
            file_locator() 
        elif option == "5":
            break

    except ValueError:
        print("please enter a number")





