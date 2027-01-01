#############################################################################################################
#
#   Function Name   : ChkNum
#   Description     : Accept one number from user and returns true if number is divisible by 5 otherwise false
#   Input           : 8  , 25
#   Output          : false , true
#   Author          : Sakshi Dnyaneshwar Mehetre
#   Date            : 01/01/26
#
###########################################################################################################

def ChkNum(iNo):
    if(iNo % 5 == 0):
        return True
    else:
        return False

def main():
    iValue = int(input("Enter Number : "))

    bRet = ChkNum(iValue)

    print(bRet)

if __name__ == "__main__":
    main()