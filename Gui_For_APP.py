import tkinter as tk
from tkinter import messagebox
import pandas as pd
myMainWindow = tk.Tk()
myMainWindow.geometry("350x500")

############# Global Variable
INPUT_FILE = "customerinfo.xlsx"
userFile = pd.read_excel(INPUT_FILE)
user_id = None
user_pass = None
login_counter = 3
login_success = False
op = None
current_user = None

class user:
    def __init__(self,rowid):
        self.user_loc = rowid

    def Load_user_info(self):
        self.__usr_db_id = str(userFile.at[self.user_loc, 'userid'])
        self.__usr_db_pass = str(userFile.at[self.user_loc, 'password'])
        self.__usr_name = str(userFile.at[self.user_loc, 'name'])
        self.__usr_pin = str(userFile.at[self.user_loc, 'pin'])
        self.__usr_balance = int(userFile.at[self.user_loc, 'balance'])

    #get methods
    def get_name(self):
        return self.__usr_name
    
    def get_id(self):
        return self.__usr_db_id
    
    def get_pass(self):
        return self.__usr_db_pass
    
    def get_pin(self):
        return self.__usr_pin
    
    def get_balance(self):
        return self.__usr_balance

    #set methods
    def set_pass(self, p):
        self.__usr_db_pass = p

    def set_pin(self, pin):
        self.__usr_pin = pin

    def set_balance(self, balance):
        self.__usr_balance = balance
    


def clear_window():
    for widget in myMainWindow.winfo_children():
        widget.destroy()

def space ():
    space = tk.Label (myMainWindow,text = "")
    space.pack(pady=1)

myMainWindow.title("User Login Form")

def login_screen():
    clear_window()
    space()
    space()
    userName = tk.Label(myMainWindow, text="User Id")
    userName.pack(anchor=tk.W, padx=40)
    global userName_box
    userName_box = tk.Entry(myMainWindow, width=100)
    userName_box.pack(anchor=tk.W, padx=40)

    space()
    userPass = tk.Label(myMainWindow,text="Password")
    userPass.pack(anchor=tk.W, padx=40)

    userPass_box = tk.Entry(myMainWindow, width=100)
    userPass_box.pack(anchor=tk.W, padx=40)
    tk.Button(myMainWindow, text= "Login", height= 2, command= lambda:validate_login(userName_box, userPass_box)).pack(pady=40)

def find_Data (user_id):
    row_no = None
    for index, row in userFile.iterrows():
        if str(row['userid']) == user_id:
            row_no = index
            break
    return row_no

def checkBalance (balance):
        if not balance.isdigit():
            messagebox.showwarning (message= "Not a valid amount\n")
            return False
        else:
            balance = int(balance)
            if (balance < 500):
                messagebox.showwarning(message= "Minimum amount for transactions is 500 BDT.\n")
                return False

            elif (balance % 500 != 0):
                messagebox.showwarning(message= "Please enter an amount in multiples of 500.\n")
                return False
            else:
                return True

def validate_login(userName_box, userPass_box):
        global login_counter, user_loc, login_success, current_user
        
        if (login_success):
            dashboard()

        login_counter -= 1
        
        user_id = userName_box.get()
        user_pass = userPass_box.get()

        user_loc = find_Data(user_id)
        if (user_loc != None):

            current_user = user(user_loc)
            current_user.Load_user_info()
            db_id = current_user.get_id()
            db_pass = current_user.get_pass()
            if (db_id==user_id and db_pass == user_pass):
                login_counter = 0
                login_success = True
                dashboard()
                
            else:
                tk.messagebox.showwarning(message= f"Wrong Password. Try again.\n{login_counter} attemp left.")
        else:
                tk.messagebox.showinfo(message= f"User ID not found. Try again.\n{login_counter} attemp left.")

        if (login_counter == 0 and login_success == False):
            messagebox.showerror("Access Denied\nLogin limitation exceeded!")
            myMainWindow.destroy()
            return

def dashboard():
    
    clear_window()
    myMainWindow.title("Banking Operations")
    tk.Label(myMainWindow, text=f"Welcome, {current_user.get_name()}", font=("Arial", 14, "bold"), fg="green").pack(pady=10)
    tk.Label(myMainWindow, text=f"Your Current Balance is : {current_user.get_balance()}\n").pack(anchor=tk.W, padx=40)
    space()

    tk.Label(myMainWindow, text= "*********** Select an option ***********").pack()
    space()

    add_bal = tk.Button(myMainWindow, text= "Add Balance", height= 2, fg="#5900FF", bg= "#DFDFDF",
                command= lambda:ab(), font=("Arial", 14), width= 20).pack(pady=5, anchor= tk.CENTER)
    withdraw_bal = tk.Button(myMainWindow, text= "Withdraw Balance", height= 2, fg="#5900FF", bg= "#DFDFDF",
                command= lambda:ab(), font=("Arial", 14), width= 20).pack(pady=5, anchor= tk.CENTER)
    transfer_bal = tk.Button(myMainWindow, text= "Transfer Balance", height= 2, fg="#5900FF", bg= "#DFDFDF",
                command= lambda:ab(), font=("Arial", 14), width= 20).pack(pady=5, anchor= tk.CENTER)
    chan_pin = tk.Button(myMainWindow, text= "Change PIN", height= 2, fg="#5900FF", bg= "#DFDFDF",
                command= lambda:ab(), font=("Arial", 14), width= 20).pack(pady=5, anchor= tk.CENTER)
    exit = tk.Button(myMainWindow, text= "Sign Out", height= 2, fg="#FF0000", bg= "#FCFCFC",
                command= lambda:sign_out(), font=("Arial", 14), width= 20).pack(pady=5, anchor= tk.CENTER)
    
def sign_out():
    tk.messagebox.showinfo(message= f"Signed Out!!")
    myMainWindow.destroy()

def ab():
    clear_window()
    myMainWindow.title("Deposit Balance")
    space()
    tk.Label(myMainWindow, text= "Enter Ammount:", font=("Arial", 14, "bold")).pack(pady=50)
    balance_box = tk.Entry(myMainWindow, width= 20)
    balance_box.pack(anchor=tk.CENTER)
    tk.Button(myMainWindow, text= "Enter", height= 2, fg='green', font=("Arial", 14, "bold"), command= lambda:validate_add_balance(balance_box)).pack(pady=10)

def validate_add_balance(balance_box):
 #re-use
    status = False
    balance = balance_box.get()
    status = checkBalance(balance)
    global pinC
    pinC = 3
    if (status):
        try:
            clear_window()
            space()
            msg  = f"You are depositing balance {balance} BDT." 
            pin_Entry(msg)
            space()
            confirm_but = tk.Button(myMainWindow, text= "Confirm", height= 2, fg='green', bg="#FCFCFC", font=("Arial", 14, "bold"),
                                    command= lambda:valid_with_func("valid_pin","add_balance", en_pin, balance))
            confirm_but.pack(pady=5)
            decline_but = tk.Button(myMainWindow, text= "Decline", height= 2, fg='red', bg="#FCFCFC",font=("Arial", 14, "bold"),
                                    command= lambda:dashboard())
            decline_but.pack(pady=10)
        except:
            messagebox.showwarning (message="An error occured.\nTry Again.")

def pin_Entry(msg):
    global en_pin
    tk.Label(myMainWindow, text= msg).pack(pady=40)
    tk.Label(myMainWindow, text="Enter PIN: ").pack()
    en_pin = tk.Entry(myMainWindow, width= 10)
    en_pin.pack()
    return

def valid_with_func(validate, func, en_pin, balance):
    global pinC
    f1 = globals().get(validate)
    f2 = globals().get(func)

    status = False
    pinC -= 1
    status = f1(en_pin)
    if (status):
        f2(balance)        
    else:
        if (pinC == 0):
            messagebox.showinfo(message="Three Attempts Done !!")
            myMainWindow.destroy()
            return
        messagebox.showinfo(message=f"Ouch! Wrong PIN.\nAttemp Left {pinC} times.")
        return

def valid_pin(en_pin):
    
    global current_user
    pin = en_pin.get()
    if current_user.get_pin() == pin :
        messagebox.showinfo(message="Correct PIN")
        return True
    else:
        return False
        
def add_balance(balance):
    global current_user
    balance = int(balance)
    current_user.set_balance(current_user.get_balance() + balance)
    messagebox.showinfo(message=f"Deposited {balance} BDT sucessfully.")
    dashboard()


#MAIN PROCESS
login_screen()
myMainWindow.mainloop()
