###FIX #########
# I have to wait for user during log in time to attemp the 4th login. Which should be like Automatically Exit when third time clicked.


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



def clear_window():
    for widget in myMainWindow.winfo_children():
        widget.destroy()

def space ():
    space = tk.Label (myMainWindow,text = "")
    space.pack(pady=1)

myMainWindow.title("User Login Form")
# myMainWindow.configure(bg="#FFF2F0")

def login_screen():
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
    global userPass_box
    userPass_box = tk.Entry(myMainWindow, width=100)
    userPass_box.pack(anchor=tk.W, padx=40)

    login_but = tk.Button(myMainWindow, text= "Login", height= 2, command= validate_login).pack(pady=40)

def find_Data (user_id):
    row_no = None

    for index, row in userFile.iterrows():
        if str(row['userid']) == user_id:
            row_no = index
            break
    return row_no

def validate_login():
        global login_counter, user_id, user_pass, user_loc, user_name, user_pin, user_balance, login_success

        
        if (login_counter == 0 and login_success == False):
            messagebox.showerror("Access Denied\n", "Login limitation exceeded!")
            myMainWindow.destroy()
            return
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
                
                tk.messagebox.showinfo(title="Login", message= "Login Sucessfull")
                #next page call dashboard here.
                dashboard()
                
            else:
                tk.messagebox.showwarning(message= f"Wrong Password. Try again.\n{login_counter} attemp left.")
        else:
                tk.messagebox.showinfo(message= f"User ID not found. Try again.\n{login_counter} attemp left.")

def dashboard():
    clear_window()
    tk.Label(myMainWindow, text=f"Welcome, {user_name}", font=("Arial", 14, "bold"), fg="green").pack(pady=10)
    tk.Label(myMainWindow, text=f"Your Current Balance is : {user_balance}\n").pack(anchor=tk.W, padx=40)
    space()

    tk.Label(myMainWindow, text= "*********** Select an option ***********").pack()
    tk.Label(myMainWindow, text= "1. Add Balance.", fg="#0082EC").pack(anchor=tk.W, padx=40)
    tk.Label(myMainWindow, text= "2. Withdraw Balance.", fg="#0082EC").pack(anchor=tk.W, padx=40)
    tk.Label(myMainWindow, text= "3. Transfer Balance.", fg="#0082EC").pack(anchor=tk.W, padx=40)
    tk.Label(myMainWindow, text= "4. Change Account PIN.", fg="#0082EC").pack(anchor=tk.W, padx=40)
    tk.Label(myMainWindow, text= "5. Enter any key to exit.", fg="#0082EC").pack(anchor=tk.W, padx=40)


#MAIN PROCESS
login_screen()
myMainWindow.mainloop()