########################################################################################
#
#   Function Name   :   DisplayReverse
#   Description     :   Accepts one number and prints that many numbers in reverse order.
#   Input           :   5
#   Output          :   1 2 3 4 5
#   Date            :   24/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#########################################################################################

def DisplayReverse(iNo):
    for i in range(iNo, 0, -1):
        print(i, end=" ")

def main():
    iValue = int(input("Enter the Number : "))

    DisplayReverse(iValue)

if __name__ == "__main__":
    main()