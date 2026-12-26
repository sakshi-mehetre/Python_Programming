##################################################################################################
#
#   Function Name   :   Cube
#   Description     :   Lambda function which accepts one number and returns cube of that number.
#   Input           :   3
#   Output          :   27
#   Date            :   25/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#################################################################################################

Cube = lambda iNo : iNo * iNo * iNo

def main():
    iValue = int(input("Enter the Number : "))

    iRet = Cube(iValue)
    print("Cube is : ",iRet)

if __name__ == "__main__":
    main()