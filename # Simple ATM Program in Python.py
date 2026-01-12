SBI_Nikhil={"Name":"Nikhil",
            "Mobile":"8310749552",
            "ATM pin":"1234",
            "Balance":20000,
            "Transaction History":[]}   # this is user data
print("Please insert your ATM card")
remaining_attempts =3
while remaining_attempts >0:
    user_pin= input("Enter your 4 digit pin:")
    if len(user_pin)==4:
        if user_pin in SBI_Nikhil['ATM pin']:
            print("wclcome To SBI Atm")
            user_input=int(input("Enter\n1.deposite money\n2.Withdray money\n3.check balance\n4.change pin\n5. tranction history"))
            if user_input==1:
              Deposite_money= int(input("Enter amout you deposite into the account:"))
              if Deposite_money>= 1000 and Deposite_money %100== 0:
                  SBI_Nikhil['Balance'] +=Deposite_money
                  SBI_Nikhil['Transaction History'].append(f"Deposited:{Deposite_money}")
                  break
              elif  user_input==2:
                   withdraw_money=int(input("Enter amount you want to withdraw from the account:"))   
                   if withdraw_money<= SBI_Nikhil['Balance'] and withdraw_money % 100==0:
                       SBI_Nikhil['Balance']-= withdraw_money
                       SBI_Nikhil['Transaction History'].append(withdraw_money)
                       print(f"You have withdraw {withdraw_money} and total balance in your account is {SBI_Nikhil['Balance']}")
                       break
                   elif user_input== 3:
                       print(f"Your total balance is {SBI_Nikhil['Balance']}")
                       break
                   else:
                       print(f"your total balance is {SBI_Nikhil['ATM pin']}and you'r trying to withdraw {withdraw_money}")                    
    else:
        remaining_attempts-=1
        if remaining_attempts>0:
            print(f"invalid pin enterd and you having {remaining_attempts}only")
        else:
            print("You have run out of attempts,your card has been teen")
            break
else:    
            print("Please enter 4 digit pin only")