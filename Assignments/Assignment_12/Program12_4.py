########################################################################################
#
#   Function Name   :   Display
#   Description     :   Accepts one number and prints that many numbers starting from 1.
#   Input           :   5
#   Output          :   1 2 3 4 5
#   Date            :   24/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#########################################################################################

def Display(iNo):
    for i in range(1, iNo + 1):
        print(i, end=" ")

def main():
    iValue = int(input("Enter the Number : "))

    Display(iValue)

if __name__ == "__main__":
    main()