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
        # print(f"Hello, {self.__user_name}, {self.__user_pin}, {self.__user_db_id}, {self.__user_db_pass}, {self.__user_balance}")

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
        userFile.at[user_loc, 'password'] = p
        userFile.to_excel(INPUT_FILE, index=False)
        self.__usr_db_pass = p

    def set_pin(self, pin):
        userFile.at[user_loc, 'pin'] = pin
        userFile.to_excel(INPUT_FILE, index=False)
        self.__usr_pin = pin

    def set_balance(self, balance):
        userFile.at[user_loc, 'balance'] = balance
        userFile.to_excel(INPUT_FILE, index=False)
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
    tk.Button(myMainWindow, text= "Login", height= 2, width= 5, command= lambda:validate_login(userName_box, userPass_box)).pack(pady=40)

def find_Data (user_id):
    row_no = None
    for index, row in userFile.iterrows():
        if str(row['userid']) == user_id:
            row_no = index
            break
    return row_no

def checkBalance (balance):
        if not balance.isdigit():
            messagebox.showwarning (message= "Amount should be in only number\n")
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
    tk.Label(myMainWindow, text=f"User id\t: {current_user.get_id()}\nBalance\t: {current_user.get_balance()}\n").pack(anchor=tk.W, padx=40)

    tk.Label(myMainWindow, text= "*********** Select an option ***********").pack()
    space()

    add_bal = tk.Button(myMainWindow, text= "Add Balance", height= 2, fg="#5900FF", bg= "#DFDFDF",
                command= lambda:ab(), font=("Arial", 14), width= 20).pack(pady=5, anchor= tk.CENTER)
    withdraw_bal = tk.Button(myMainWindow, text= "Withdraw Balance", height= 2, fg="#5900FF", bg= "#DFDFDF",
                command= lambda:wb(), font=("Arial", 14), width= 20).pack(pady=5, anchor= tk.CENTER)
    transfer_bal = tk.Button(myMainWindow, text= "Transfer Balance", height= 2, fg="#5900FF", bg= "#DFDFDF",
                command= lambda:tb(), font=("Arial", 14), width= 20).pack(pady=5, anchor= tk.CENTER)
    chan_pin = tk.Button(myMainWindow, text= "Change PIN", height= 2, fg="#5900FF", bg= "#DFDFDF",
                command= lambda:cp(), font=("Arial", 14), width= 20).pack(pady=5, anchor= tk.CENTER)
    exit = tk.Button(myMainWindow, text= "Sign Out", height= 2, fg="#FF0000", bg= "#FCFCFC",
                command= lambda:sign_out(), font=("Arial", 14, 'bold'), width= 20).pack(pady=5, anchor= tk.CENTER)
    
def sign_out():
    tk.messagebox.showinfo(message= f"Signed Out!!")
    myMainWindow.quit()

def decline_but():
    decline_but = tk.Button(myMainWindow, text= "Decline", width=8, height= 2, fg='red', bg="#FCFCFC",font=("Arial", 14, "bold"),
                            command= lambda:dashboard())
    decline_but.pack(pady=10)

def pin_Entry(msg):
    global en_pin
    tk.Label(myMainWindow, text= msg).pack(pady=40, padx= 10)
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

def ab():
    clear_window()
    myMainWindow.title("Deposit Balance")
    space()
    tk.Label(myMainWindow, text= "Enter Ammount:", font=("Arial", 14, "bold")).pack(pady=50)
    balance_box = tk.Entry(myMainWindow, width= 20)
    balance_box.pack(anchor=tk.CENTER)
    tk.Button(myMainWindow, text= "Enter", width=8, height= 2, fg='green', font=("Arial", 14, "bold"), command= lambda:validate_add_balance(balance_box)).pack(pady=10)
 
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
            msg  = f"You are depositing {balance} BDT." 
            pin_Entry(msg)
            space()
            confirm_but = tk.Button(myMainWindow, text= "Confirm", width=8, height= 2, fg='green', bg="#FCFCFC", font=("Arial", 14, "bold"),
                                    command= lambda:valid_with_func("valid_pin","add_balance", en_pin, balance))    
            confirm_but.pack(pady=5)
            decline_but()
        except:
            messagebox.showwarning (message="An error occured.\nTry Again.")
            
def wb():
    clear_window()
    myMainWindow.title("Withdraw Balance")
    space()
    tk.Label(myMainWindow, text= "Enter Ammount:", font=("Arial", 14, "bold")).pack(pady=50)
    balance_box = tk.Entry(myMainWindow, width= 20)
    balance_box.pack(anchor=tk.CENTER)
    tk.Button(myMainWindow, text= "Withdraw", width=8, height= 2, fg='green', font=("Arial", 14, "bold"), 
              command= lambda:validate_withdraw_balance(balance_box)).pack(pady=10)

def tb():
    clear_window()
    myMainWindow.title("Transfer Balance")
    space()
    space()
    space()
    rcv_id = tk.Label(myMainWindow, text= "Enter User ID:", font=("Arial", 14, "bold"))
    rcv_id.pack(padx=5, pady=10)
    rcv_id_box = tk.Entry(myMainWindow, width= 15)
    rcv_id_box.pack()

    validate_but = tk.Button(myMainWindow, text= "Validate", width=8, height= 2, fg='green', font=("Arial", 14, "bold"), 
                  command= lambda:validateRcvID(rcv_id_box))
    validate_but.pack(pady=10)
    
def validateRcvID (rcv_id_box):
    global rcvId_row
    rcvId_row = None
    rcvId_row = find_Data(rcv_id_box.get())

    if (rcvId_row == None):
            messagebox.showerror (message= "User ID Not Found\n")
    else:
        clear_window()
        space()
        tk.Label (myMainWindow, text="Receiver Details").pack(pady=30)

        global receiver
        receiver = user(rcvId_row)
        receiver.Load_user_info()
        
        tk.Label(myMainWindow, text= f"User ID: {receiver.get_id()}", font=("Arial", 14, "bold")).pack(anchor='w', padx= 20)
        tk.Label(myMainWindow, text= f"User Name: {receiver.get_name()}", font=("Arial", 14, "bold")).pack(anchor='w', padx= 20, pady= 5)

        tk.Label(myMainWindow, text= "Enter Ammount:", font=("Arial", 14, "bold")).pack(pady=20)
        balance_box = tk.Entry(myMainWindow, width= 20)
        balance_box.pack(anchor=tk.CENTER)
        
        tk.Button(myMainWindow, text= "Transfer", width=8, height= 2, fg='green', font=("Arial", 14, "bold"), 
                  command= lambda:validate_transfer_balance(balance_box)).pack(pady=5)
            
        tk.Button(myMainWindow, text= "Back", width=8, height= 2, fg='red', font=("Arial", 14, "bold"), 
                          command= lambda:dashboard()).pack()
        
def validate_withdraw_balance(balance_box):
 #re-use
    status = False
    balance = balance_box.get()
    status = checkBalance(balance)
    global pinC, sucess_msg
    pinC = 3
    if (status):
        if (current_user.get_balance() - int (balance) < 100):
            messagebox.showwarning (message="You don't have that money.\nTry Again.")
            return dashboard()
        else:
            try:
                clear_window()
                space()
                msg  = f"You are withdrawing {balance} BDT."
                sucess_msg = f"Ammount withdrawn {balance} BDT sucessfully." 
                pin_Entry(msg)
                space()
                confirm_but = tk.Button(myMainWindow, text= "Confirm", width=8, height= 2, fg='green', bg="#FCFCFC", font=("Arial", 14, "bold"),
                                        command= lambda:valid_with_func("valid_pin","withdraw_balance", en_pin, balance))    
                confirm_but.pack(pady=5)
                decline_but()
            except:
                messagebox.showwarning (message="An error occured.\nTry Again.")

def validate_transfer_balance(balance_box):
    global pinC
    pinC = 3
    balance = balance_box.get()
    global sucess_msg
        
    if not balance.isdigit():
        messagebox.showwarning (message= "PIN\n")
    elif (int (balance) < 100):
        messagebox.showwarning (message= "Minimum Ammount for Transfer Balance is 100 BDT\n")
    elif (current_user.get_balance() - int (balance) < 100):
        messagebox.showwarning (message="You don't have that money.\nTry Again.")
        return dashboard()
    else:
        try:
            clear_window()
            space()
            msg  = f"You are Transfering {balance} BDT."
            sucess_msg = f"Ammount Transfered {balance} BDT sucessfully."
            pin_Entry(msg)
            space()
            confirm_but = tk.Button(myMainWindow, text= "Confirm", width=8, height= 2, fg='green', bg="#FCFCFC", font=("Arial", 14, "bold"),
                                    command= lambda:valid_with_func("valid_pin","transfer_balance", en_pin, balance))    
            confirm_but.pack(pady=5)
            decline_but()
        except:
            messagebox.showwarning (message="An error occured.\nTry Again.")
        
def add_balance(balance):
    global current_user
    balance = int(balance)
    current_user.set_balance(current_user.get_balance() + balance)
    messagebox.showinfo(message=f"Deposited {balance} BDT sucessfully.")
    dashboard()

def withdraw_balance(balance):
    global current_user, sucess_msg
    balance = int(balance)
    current_user.set_balance(current_user.get_balance() - balance)
    messagebox.showinfo(message=sucess_msg)
    dashboard()

def transfer_balance(balance):
    global current_user, sucess_msg, rcv_id
    balance = int(balance)

    current_user.set_balance(current_user.get_balance() - balance)
    receiver.set_balance(receiver.get_balance() + balance)

    messagebox.showinfo(message=sucess_msg)
    dashboard()

def cp():

    clear_window()
    myMainWindow.title("Change PIN")
    msg = f"Hello, {current_user.get_name()}\n"
    pin_Entry(msg)
    
    tk.Button(myMainWindow, text= "Enter", width=8, height= 2, fg='green', bg="#FCFCFC", font=("Arial", 14, "bold"),
                                        command= lambda:enter_new_pin()).pack()
    decline_but()

def enter_new_pin():

    global en_pin
    myMainWindow.title("Set New Pin")
    if (valid_pin(en_pin)):
        clear_window()
        space()
        space()
        tk.Label (myMainWindow, text= "Enter New PIN").pack(anchor='w', padx=40)
        new_pin_box = tk.Entry(myMainWindow, width= 20)
        new_pin_box.pack(anchor='center', pady=10)

        tk.Label (myMainWindow, text= "Confirm New PIN").pack(anchor='w',padx=40)
        new_pin_box_2 = tk.Entry(myMainWindow, width= 20)
        new_pin_box_2.pack(anchor='center', pady=10)

        confirm_but = tk.Button(myMainWindow, text= "Confirm", width=8, height= 2, fg='green', bg="#FCFCFC", font=("Arial", 14, "bold"),
                                    command= lambda:change_pin(new_pin_box,new_pin_box_2))    
        confirm_but.pack(pady=5)
        decline_but()
    else:
        messagebox.showwarning(message= "Wrong PIN")
        return cp()

def change_pin(p1,p2):
    new_pin = p1.get()
    confirm_pin = p2.get()
    
    if (len(new_pin)== 0 or len(confirm_pin)== 0):
        messagebox.showwarning(message="Field can not be leave empty")
        return
    
    elif (not len(new_pin)== 4 or not len(confirm_pin)== 4):
        messagebox.showwarning(message="PIN should be in only four digit")
        return
    
    elif (not new_pin.isdigit() or not confirm_pin.isdigit() ):
        messagebox.showwarning(message="No character in PIN is allowed")
        return
    
    # elif (new_pin<)
    else:
        if (new_pin == confirm_pin):
            current_user.set_pin(p1)
            messagebox.showinfo(message="Pin Changed Successfully")
            dashboard()
        else:
            messagebox.showerror(message="Not matched")
            cp()


#MAIN PROCESS
login_screen()
myMainWindow.mainloop()
