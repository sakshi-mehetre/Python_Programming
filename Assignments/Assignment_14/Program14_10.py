##################################################################################################
#
#   Function Name   :   LargestNumber
#   Description     :   Lambda function which accepts three numbers and returns largest number.
#   Input           :   10 , 20 , 30
#   Output          :   30
#   Date            :   25/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#################################################################################################

LargestNumber = lambda No1, No2, No3 : No1 if No1 > No2 and No1 > No3 else (No2 if No2 > No3 else No3) 

def main():
    iValue1 = int(input("Enter the first Number : "))
    iValue2 = int(input("Enter the second number : "))
    iValue3 = int(input("Enter the third number : "))

    iRet = LargestNumber(iValue1, iValue2, iValue3)

    print("Largest Number is : ",iRet)

if __name__ == "__main__":
    main()