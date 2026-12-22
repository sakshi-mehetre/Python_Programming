################################################################
#
#   Function Name   :   DisplayOdd
#   Description     :   Print all odd number till the given number.
#   Input           :   10
#   Output          :   1 3 5 7 9
#   Date            :   23/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
################################################################

def DisplayOdd(iNo):
    for i in range(1, iNo + 1):
        if(i % 2 != 0):
            print(i, end=" ")

def main():
    iValue = int(input("Enter the Number : "))

    print("Odd numbers are : ")
    DisplayOdd(iValue)

if __name__ == "__main__":
    main()