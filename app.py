import module as md
import os

isTrue = True 

while isTrue:
    print("=================")
    print("Currency Exchange")
    print("=================")
    print(" ")
    print("1.Exchange rates")
    print("2.Exchange")
    print("3.Exit")
    #To do : add one more item to know the exchange based one the ammount of their current currency

    option = int(input("> "))
    if option == 1:
        try:
            #To do : add input validation for the currency code
            x = input("What is your current currency?(Enter only the code): ")
            y = input("What rates did you want exchange into?(Enter only the code): ")
            os.system("cls")
            data = md.CallingAPI(x)
            rate = md.ConvExchangeRate(x,y,data)
            latest , upcoming = md.TimeUpdated(data)
            print("=================")
            print("Currency Exchange")
            print("=================")
            print(" ")
            print(f"Updated as of {latest}")
            print(f"{y} {rate}")
            print(f"Will be updated daily on {upcoming}")
            print(" ")
            os.system("pause")
        except KeyError:
            print("Wrong currency code!")
            
    elif option == 2:
        try:
            x = input("What is your current currency?(Enter only the code): ")
            y = input("What rates did you want exchange into?(Enter only the code): ")
            z = float(input("How many would you like to convert?(current currency): "))
            data = md.CallingAPI(x)
            rate = md.ConvExchangeRate(x,y,data)
            converted = md.ConvExchange(y,z,data)
            latest , upcoming = md.TimeUpdated(data)
            
            print("=================")
            print("Currency Exchange")
            print("=================")
            print(" ")
            print(f"Updated as of {latest}")
            print(f"The rate per {x} is {y} {rate}")
            print(f"Based on your amount your exchange is")
            print(f"{z} {x} = {y} {converted}")
            print(f"Will be updated daily on {upcoming}")
            print(" ")
            os.system("pause")
            os.system("cls")
        except KeyError:
            print("Please input properly")
        
    elif option == 3:
        os.system('cls')
        md.Close()
    else:
        print("Error")

   


