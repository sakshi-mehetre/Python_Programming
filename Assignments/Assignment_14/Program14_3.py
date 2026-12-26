##################################################################################################
#
#   Function Name   :   Maximum
#   Description     :   Lambda function which accepts two numbers and returns maximum number.
#   Input           :   10, 20
#   Output          :   20
#   Date            :   25/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#################################################################################################

Maximun = lambda iNo1, iNo2 : iNo1 if iNo1 > iNo2 else iNo2

def main():
    iValue1 = int(input("Enter the first Number : "))
    iValue2 = int(input("Enter the Sececond Number : "))

    iRet = Maximun(iValue1, iValue2)

    print("Maximum Number is :", iRet)


if __name__ == "__main__":
    main()