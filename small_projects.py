## - support variables
ca = float(5000)
opin=123
cpin = 0

## - Pin/ Security Code
pin  = int(input("Enter the PIN::"))


## check the new Pin to old pin
if pin == opin:
    print("=======================================================")
    print('         A T M   M A N A G E ME N T   S Y S T E M')
    print("=======================================================")
    print('1. ACCOUNT INFORMATION')
    print("2. DEPOSIT")
    print("3. WITHDRAWAL")
    print('4. CHANGE PIN')
    print('5. EXIT')
    print('*******************************************************')
    cho = int(input("Enter your Choice::"))
    print('\n\n\n')

    if cho == 1:
        print("=======================================================")
        print('        A C C O U N T   I N F O R M A T I O N')
        print("=======================================================")
        print('A/c number :: 125444')
        print('A/c Holder Name :: XXXXXXXXXXXXXX')
        print('Bank Name ::')
        print("Current Amount :: ",ca,'/-')
        print('*******************************************************')
    
    
    elif cho == 2:
        print("=======================================================")
        print('                 D E P O S I T')
        print("=======================================================")
        print("Balance Amount :: ",ca,'/-')
        da = int(input("Enter your Amount to be Deposited::"))
        print("your Amount Rs.",da,"is successfully Deposited...")
        print('*******************************************************')
        print("Current Amount ::", ca + da,"/-")
        print('*******************************************************')

    
    elif cho == 3:
        print("=======================================================")
        print('                 W I T H D R A W A L')
        print("=======================================================")
        print("Balance Amount :: ",ca,'/-')
        wa = int(input("Enter your Amount to be Withdrawal::"))
        print("your Amount Rs.",wa,"is successfully Deposited...")
        print('*******************************************************')
        print("Current Amount ::", ca - wa,"/-")
        print('*******************************************************')
    
    
    elif cho == 4:
        print("=======================================================")
        print('                 C H A N G E   P I N ')
        print("=======================================================")
        cho = input("Are you sure?(y/n)")
        if cho == 'y':
            print("\n\n\n\n\n\n\n")

            pin = int(input('Enter your Current Pin :'))
            if pin == opin:
                npin = int(input('Enter your New Pin :'))
                print('\n\n\n\n\n\n\n\n\n\n\n')
                print('Your Pin is Successfully Change..!')
            else:
                exit(0)
        else:
            exit(0)

    
    elif cho == 5:
        exit(0)

else:
    print('Check your pin...?')