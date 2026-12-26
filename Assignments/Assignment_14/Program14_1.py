##################################################################################################
#
#   Function Name   :   Square
#   Description     :   Lambda function which accepts one number and returns square of that number.
#   Input           :   5
#   Output          :   25
#   Date            :   25/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#################################################################################################

Square = lambda iNo : iNo * iNo

def main():
    iValue = int(input("Enter the Number : "))

    iRet = Square(iValue)
    print("Square is : ",iRet)

if __name__ == "__main__":
    main()