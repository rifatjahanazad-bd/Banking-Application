import tkinter
from tkinter import messagebox
import pandas as pd
myMainWindow = tkinter.Tk()
myMainWindow.geometry("400x500")

############# Global Variable
INPUT_FILE = "customerinfo.xlsx"
userFile = pd.read_excel(INPUT_FILE)

######################.       USER         .##################
user_id = None
user_pass = None
login_counter = 3
login_success = False
current_user = None
max_withdraw = 4000
rcv_acc = None
rcv_loc = None
rcv_user = None
rcv_balance = None


############ BACKEND

class backend():
    def find_Data (user_id):
        row_no = None
        for index, row in userFile.iterrows():
            if str(row['userid']) == user_id:
                row_no = index
                break
        return row_no
    
    
    def validate_login():
        while (login_counter >= 0 and login_success==False):

            if (login_counter == 0):
                print("Limitation Exceed")
                break
            login_counter = login_counter -1

            # user_id = input("Enter your user id: ")
            # user_pass = input ("Enter your password: ")
            user_id = '1234'
            user_pass = 'xxxx'

            user_loc = find_Data(user_id)

            if (user_loc != None):
                db_id = str(userFile.at[user_loc, 'userid'])
                db_pass = str(userFile.at[user_loc, 'password'])

                if (db_id==user_id and db_pass == user_pass):
                    login_counter = 0
                    user_name = str(userFile.at[user_loc, 'name'])
                    user_pin = str(userFile.at[user_loc, 'pin'])
                    user_balance = int(userFile.at[user_loc, 'balance'])
                    current_user = user(user_name,user_balance,user_pin)
                    login_success = True

                else:
                    print("Sorry, Password mismatched. Please try Again.")

            else:
                    print("Sorry, ID Mismatched. Please try Again.")



#################GUI

def space ():
    space = tkinter.Label (myMainWindow,text = "\n")
    space.pack()




space()
myMainWindow.title("User Login Form")
# myMainWindow.configure(bg="#F5CDC6")

space()

userName = tkinter.Label(myMainWindow, text="User Id")
userName.pack(anchor=tkinter.W, padx=40)
userName_box = tkinter.Entry (myMainWindow, width=100)
userName_box.pack(anchor=tkinter.W, padx=40)


userPass = tkinter.Label(myMainWindow,text="Password")
userPass.pack(anchor=tkinter.W, padx=40)
userPass_box = tkinter.Entry(myMainWindow, width=100)
userPass_box.pack(anchor=tkinter.W, padx=40)

def get_usr_data ():
    userid = userName_box.get()
    passwrd = userPass_box.get()
    messagebox.showinfo("Log in", "Login Successful")
space()
login = tkinter.Button(myMainWindow, text="Login", height= 2, command=get_usr_data)
login.pack()


myMainWindow.mainloop()