#############################################################################################################
#
#   Function Name   : Check
#   Description     : Accept number from user and check whether that number is positive or negative
#   Input           : 11      , -8 , 0
#   Output          : Positive , negative , zero
#   Author          : Sakshi Dnyaneshwar Mehetre
#   Date            : 01/01/26
#
###########################################################################################################

def Check(No):
    if(No > 0):
        print("Positive number")
    elif(No < 0):
        print("Negative Number")
    else:
        print("Zero")

def main():
    Value = int(input("Enter Number : "))

    Check(Value)

if __name__ == "__main__":
    main()