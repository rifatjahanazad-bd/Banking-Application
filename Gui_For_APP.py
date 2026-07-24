###FIX #########
# FIX VARIABLE FLOW, FUNCTION VARIABLES, VARIABLE NAMES
# Box not showing before click
########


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
user_name = None
user_pin = None
user_balance = None
login_counter = 3
login_success = False
op = None


def clear_window():
    for widget in myMainWindow.winfo_children():
        widget.destroy()

def space ():
    space = tk.Label (myMainWindow,text = "")
    space.pack(pady=1)

myMainWindow.title("User Login Form")
# myMainWindow.configure(bg="#FFF2F0")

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
    tk.Button(myMainWindow, text= "Login", height= 2, command= lambda:validate_login(userPass_box)).pack(pady=40)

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

def validate_login(userPass_box):
        global login_counter, user_id, user_pass, user_loc, user_name, user_pin, user_balance, login_success
        
        if (login_success):
            dashboard()

        login_counter -= 1
        
        user_id = userName_box.get()
        user_pass = userPass_box.get()

        user_loc = find_Data(user_id)

        if (user_loc != None):
            db_id = str(userFile.at[user_loc, 'userid'])
            db_pass = str(userFile.at[user_loc, 'password'])

            if (db_id==user_id and db_pass == user_pass):
                login_counter = 0
                user_name = str(userFile.at[user_loc, 'name'])
                user_pin = str(userFile.at[user_loc, 'pin'])
                user_balance = int(userFile.at[user_loc, 'balance'])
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
    tk.Label(myMainWindow, text=f"Welcome, {user_name}", font=("Arial", 14, "bold"), fg="green").pack(pady=10)
    tk.Label(myMainWindow, text=f"Your Current Balance is : {user_balance}\n").pack(anchor=tk.W, padx=40)
    space()

    tk.Label(myMainWindow, text= "*********** Select an option ***********").pack()
    tk.Label(myMainWindow, text= "1. Add Balance.", fg="#0082EC").pack(anchor=tk.W, padx=40)
    tk.Label(myMainWindow, text= "2. Withdraw Balance.", fg="#0082EC").pack(anchor=tk.W, padx=40)
    tk.Label(myMainWindow, text= "3. Transfer Balance.", fg="#0082EC").pack(anchor=tk.W, padx=40)
    tk.Label(myMainWindow, text= "4. Change Account PIN.", fg="#0082EC").pack(anchor=tk.W, padx=40)
    tk.Label(myMainWindow, text= "5. Enter any key to exit.", fg="#0082EC").pack(anchor=tk.W, padx=40)
    space()
    op = tk.Entry(myMainWindow, width= 5, fg="#ca0000")
    op.pack(anchor=tk.CENTER)
    tk.Button(myMainWindow, text= "Enter", height= 2, fg='green', command= lambda:validate_op(op), font=("Arial", 14, "bold"), bg="white").pack(pady=10)

def validate_op(op):
    Enter_opt = op.get()
    if Enter_opt == '1':
        ab()
    else:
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
#variable issue

def validate_add_balance(balance_box):
 #re-use
    status = False
    balance = balance_box.get()
    status = checkBalance(balance)
    pinC = 3
    if (status):
        try:
            clear_window()
            space()
            msg  = f"You are depositing balance {balance} BDT." 
            pin_Entry(msg)
            confirm_but = tk.Button(myMainWindow, text= "Confirm", height= 2, fg='green', font=("Arial", 14, "bold"), command= lambda:valid_with_func("valid_pin","add_balance", pinC, en_pin, balance))
            confirm_but.pack(pady=10)
        except:
            messagebox.showwarning (message="An error occured.\nTry Again.")

def pin_Entry(msg):
    global en_pin
    tk.Label(myMainWindow, text= msg).pack(pady=40)
    tk.Label(myMainWindow, text="Enter PIN: ").pack()
    en_pin = tk.Entry(myMainWindow, width= 10)
    en_pin.pack()
    return

def valid_with_func(validate, func, pinC, en_pin, balance):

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
    pin = en_pin.get()
    if user_pin == pin :
        messagebox.showinfo(message="Correct PIN")
        return True
    else:
        return False
        
def add_balance(balance):
    global user_balance
    balance = int(balance)
    user_balance += balance
    messagebox.showinfo(message=f"Deposited {balance} BDT sucessfully.")
    dashboard()


#MAIN PROCESS
login_screen()
myMainWindow.mainloop()
