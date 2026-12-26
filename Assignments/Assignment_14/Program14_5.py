##################################################################################################
#
#   Function Name   :   Even
#   Description     :   Lambda function which accepts one number and returns True if number is even otherwise False.
#   Input           :   10
#   Output          :   True
#   Date            :   25/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#################################################################################################

Even = lambda iNo : iNo % 2 == 0

def main():
    iValue = int(input("Enter the Number : "))

    iRet = Even(iValue)

    print(iRet)

if __name__ == "__main__":
    main()