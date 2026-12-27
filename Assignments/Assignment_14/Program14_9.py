##################################################################################################
#
#   Function Name   :   Multiplication
#   Description     :   Lambda function which accepts two numbers and returns Multiplication
#   Input           :   10 , 5
#   Output          :   50
#   Date            :   25/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#################################################################################################

Multiplication = lambda iNo1, iNo2 : iNo1 * iNo2

def main():
    iValue1 = int(input("Enter the first Number : "))
    iValue2 = int(input("Enter the second number : "))

    iRet = Multiplication(iValue1, iValue2)

    print("Multiplication is : ",iRet)

if __name__ == "__main__":
    main()