#ATM WITHDRAWAL SYSTEM
print("ATM ACCOUNT")
print("1.Check Balance\n2.Credit Amount\n3.Deposit Amount")

bank_balance=222
acc_password=404

#____________FUNCTIONS_________________________________
def check_Balance():
   print(f"Total Bank balance is :{bank_balance}")

def credit():
    global bank_balance
    amount=int(input("Enter the amount:"))
    if(amount<bank_balance):
        bank_balance -= amount
        print(f"{amount} was Depoisited.\nTotal Bank Balance is :{bank_balance}")
        
    else:
        print(f"You don't have enough money to deposit.\nPlease deposit within your balance amount:{bank_balance}")

def deposit():
    global bank_balance
    amount=int(input("Enter the amount:"))
    bank_balance += amount
    print(f"{amount} was Depoisited.\nTotal Bank Balance is :{bank_balance}")
   
#____________CONDITIONS_________________________________
pass_check=0
pass_limits=3

while True:
    option=input("\nSELECT THE OPTION(1,2,3):")
    
    if(option=="1"):
       check_Balance()
          
    elif(option=="2"):
        while True:
            pasWORD=int(input("Enter your account password:"))
            if(pasWORD==acc_password):
                credit()
            else:
                print("wrong password!.\nTry Again")
                pass_check +=1
                if(pass_check == pass_limits):
                    print("Too many wrong attempts. Card blocked!")
                    exit() 
                      
    elif(option=="3"):
        while True:
            pasWORD=int(input("Enter your account password:"))
            if(pasWORD==acc_password):
                deposit()
            else:
                print("wrong password!.\nTry Again")
                pass_check +=1
                if(pass_check == pass_limits):
                    print("Too many wrong attempts. Card blocked!")
                    exit() 
            
    else:
        print("invalid option")         
        
    if(pass_check==pass_limits):
        print("Too many wrong attempts. Card blocked!")
        break           
    
     
        
        
        
    
    
    