#####################################################################################
#
#   Function Name   :   DisplayEven
#   Description     :   Accept one number and print all even number till that number.
#   Input           :   10
#   Output          :   2 4 6 8 10
#   Date            :   23/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#####################################################################################

def DisplayEven(iNo):
    for i in range(1, iNo + 1):
        if(i % 2 == 0):
            print(i, end=" ")

def main():
    iValue = int(input("Enter the Number : "))

    print("Even numbers are : ")
    DisplayEven(iValue)

if __name__ == "__main__":
    main()