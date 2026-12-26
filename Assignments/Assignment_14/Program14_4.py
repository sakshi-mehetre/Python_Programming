##################################################################################################
#
#   Function Name   :   Minimum
#   Description     :   Lambda function which accepts two numbers and returns minimum number.
#   Input           :   10, 20
#   Output          :   10
#   Date            :   25/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#################################################################################################

Minimum = lambda iNo1, iNo2 : iNo1 if iNo1 < iNo2 else iNo2

def main():
    iValue1 = int(input("Enter the first Number : "))
    iValue2 = int(input("Enter the Second Number : "))

    iRet = Minimum(iValue1, iValue2)

    print("Minimum Number is :", iRet)


if __name__ == "__main__":
    main()