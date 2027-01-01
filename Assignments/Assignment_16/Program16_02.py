#############################################################################################################
#
#   Function Name   : ChkNum
#   Description     : Accepts one parameter as number. if number is even display even number otherwise odd
#   Input           : 11
#   Output          : Odd number
#   Author          : Sakshi Dnyaneshwar Mehetre
#   Date            : 01/01/26
#
###########################################################################################################

def ChkNum(No):
    if(No % 2 == 0):
        return True
    else:
        return False

def main():
    iValue = int(input("Enter the Number : "))

    bRet = ChkNum(iValue)

    if(bRet == True):
        print("Even Number")
    else:
        print("Odd number")
    
if __name__ == "__main__":
    main()