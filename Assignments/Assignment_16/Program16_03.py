#############################################################################################################
#
#   Function Name   : Add
#   Description     : Accepts two number from user and return addition of that two number.
#   Input           : 11, 5
#   Output          : 16
#   Author          : Sakshi Dnyaneshwar Mehetre
#   Date            : 01/01/26
#
###########################################################################################################

def Add(No1,No2):
    return No1 + No2

def main():
    iValue1 = int(input("Enter the first Number : "))
    iValue2 = int(input("Enter the Second Number : "))

    Ans = Add(iValue1,iValue2)

    print("Addition is :", Ans)
        
if __name__ == "__main__":
    main()