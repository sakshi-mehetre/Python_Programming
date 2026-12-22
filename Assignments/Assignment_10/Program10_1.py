################################################################
#
#   Function Name   :   Multiplication
#   Description     :   Print Multiplication table of the given number.
#   Input           :   4
#   Output          :   4 8 12 16 20 24 28 36 40
#   Date            :   23/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
################################################################

def Multiplication(iNo):
    for i in range(1, 11):
        print(iNo * i, end=" ")

def main():
    iValue = int(input("Enter the Number : "))

    print("Multiplication table of that number is : ")
    Multiplication(iValue)

if __name__ == "__main__":
    main()