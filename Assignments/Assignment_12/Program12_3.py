########################################################################################
#
#   Function Name   :   Arithmetic
#   Description     :   Accepts two numbers and prints addition, subtraction, 
#                       multiplication and division.
#   Date            :   24/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#########################################################################################


def Arithmetic(iNo1, iNo2):
    print("Addition is :", iNo1 + iNo2)
    print("Subtraction is :", iNo1 - iNo2)
    print("Multiplication is :", iNo1 * iNo2)

    if(iNo2 != 0):
        print("Division is :", iNo1 / iNo2)
    else:
        print("Division is not possible")

def main():
    iValue1 = int(input("Enter first number : "))
    iValue2 = int(input("Enter second number : "))

    Arithmetic(iValue1, iValue2)

if __name__ == "__main__":
    main()