##################################################################################################
#
#   Function Name   :   Addition
#   Description     :   Lambda function which accepts two numbers and returns addition.
#   Input           :   10 , 20
#   Output          :   30
#   Date            :   25/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#################################################################################################

Addition = lambda iNo1, iNo2 : iNo1 + iNo2

def main():
    iValue1 = int(input("Enter the first Number : "))
    iValue2 = int(input("Enter the second number : "))

    iRet = Addition(iValue1, iValue2)

    print("Addition is : ",iRet)

if __name__ == "__main__":
    main()