import pandas as pd

#global variables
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

class user():
    def __init__ (self,name,balance,pin):
        self.name = name
        self.balance = balance
        self.pin = pin
        
    def msg (self):
        print (f"Hi, {self.name}\nYour Account Balance is {self.balance}")

def find_Data (user_id):
    row_no = None

    for index, row in userFile.iterrows():
        if str(row['userid']) == user_id:
            row_no = index
            break
    return row_no

class Useroptions():

    # def __init__ (self,current_user_obj):
    #     super().__init__(current_user_obj.name, current_user_obj.balance, current_user_obj.pin)

    def checkBalance (balance):
        balance = str(balance)
        if not balance.isdigit():
            print ("Not a valid ammount\n")
            return False
        else:
            balance = int(balance)
            if (balance < 500):
                print("Minimum amount for transactions is 500 BDT.\n")
                return False

            elif (balance % 500 != 0):
                print("Please enter an amount in multiples of 500.\n")
                return False
            else:
                return True

            
    def ab ():
        confirm = None
        try: 
            add_balance = int (input ("Enter Ammount: "))
        except Exception:
            print ("Invalid Data Type. Select Again.\n")
            main_func()

        status = Useroptions.checkBalance(add_balance)

        while status:
            
            confirm = input(f"You are depositing balance {add_balance} BDT. Enter PIN to confirm: ")
            if (confirm == current_user.pin):
                current_user.balance = current_user.balance + add_balance
                print(f"\nAmmount deposited - {add_balance} BDT to your account")
                print ("*****Deposit Sucessful. Returning to options.*****\n")
                #Later >> update in excell.
                status = False
                main_func()

            else:
                print("PIN MIS-MATCHED!!!\n")
                status = False
                main_func()
    
        
    def wb ():
        confirm = None
        status = None
        draw_balance = None
        try: 
            draw_balance = int (input ("Enter Ammount: "))
        except Exception:
            print ("Invalid Data Type. Select Again.\n")
            main_func()
        
        if (current_user.balance - draw_balance < 100):
            print("Sorry, You don't have that much balance.\n")
            status= False
        elif(draw_balance > max_withdraw):
            print("Sorry, At one time you can't withdraw that much money\n")
            status= False
        else:
            status = Useroptions.checkBalance(draw_balance)

        while status:
            
            draw_balance = int(draw_balance)
            confirm = input(f"You are withdrawing balance {draw_balance} BDT. Enter PIN to confirm: ")
            if (confirm == current_user.pin):
                current_user.balance = current_user.balance - draw_balance
                print(f"Ammount Depositied - {draw_balance} BDT to your account")
                print (">>\t*****Deposit Sucessful. Returning to options.*****\n")
                #Later >> update in excell.
                status = False
                main_func()
            else:
                print("PIN MIS-MATCHED!!!\n")
                status = False
                main_func()
    def tb ():
        global rcv_acc, rcv_loc, rcv_balance, rcv_user

        ammount = None, crntTotalBalance = None
        status = True

        rcv_acc = input("Enter Receiver User id: ")
        rcv_loc = find_Data(rcv_acc)

        if (rcv_loc != None):
            rcv_balance = int(userFile.at[rcv_loc, 'balance'])
            rcv_user = str(userFile.at[rcv_loc, 'name'])
            try: 
                ammount = int (input ("Enter Ammount: "))
            except Exception:
                print ("Invalid Data Type. Select Again.\n")
                main_func()
            
            if (current_user.balance - ammount < 100):
                print("Sorry, Insufficient Balance.\n")
                status = False
            
            if (ammount < 50):
                print("Minimum amount for transactions is 50 BDT.\n")
                status = False

            while status:
                confirm = input(f"You are transferring balance {ammount} BDT. Enter PIN to confirm: ")
                crntTotalBalance = current_user.balance + rcv_balance

                if (confirm == current_user.pin):
                    current_user.balance = current_user.balance - ammount
                    rcv_balance = rcv_balance + ammount
                    if (current_user.balance + rcv_balance == crntTotalBalance):
                        print(f"Ammount Transferred - {ammount} BDT to {rcv_user} account")
                        print (">>\t*****Transfer Sucessful. Returning to options.*****\n")
                        #Later >> update in excell.
                        status = False
                        main_func()
                    else:
                        print("Error Occured. Try Again.\n")
                        break
                else:
                    print("PIN MIS-MATCHED!!!\n")
                    status = False
                    main_func()
        else:
            print("Sorry, Reciever Account not found. Try Again.\n")

    def cp ():
        pass
    def e():
        pass


print ("Dear Customer,")

######################.       Login Session         .##################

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

def main_func ():
    global login_success
    while login_success:
        current_user.msg()
        op = input (f"\n*********** Select an option ***********\n\t1. Add Balance.\n\t2. Withdraw Balance.\n\t3. Transfer Balance.\n\t4. Change Account PIN.\n\t5. Enter any key to exit.\n:")
        #Later:edge cases for op
        if op == '1':
            Useroptions.ab()
        elif op == '2':
            Useroptions.wb()
        elif op == '3':
            Useroptions.tb()
        else:
            print("Thank You.")
            login_success = False
            break

#####main

main_func()