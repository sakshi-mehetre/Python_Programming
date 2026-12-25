########################################################################################
#
#   Function Name   :   CheckPerfect
#   Description     :   Accepts number and check whether it is perfect or not.
#   Input           :   6
#   Output          :   It is perfect number
#   Date            :   25/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#########################################################################################

def ChkPerfect(iNo):
    iSum = 0

    for i in range(1, iNo):
        if(iNo % i == 0):
            iSum = iSum + i

    if(iSum == iNo):
        return True
    else:
        return False

def main():
    iValue = int(input("Enter the Number : "))

    bRet = ChkPerfect(iValue)

    if(bRet == True):
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

if __name__ == "__main__":
    main()