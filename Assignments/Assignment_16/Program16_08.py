#############################################################################################################
#
#   Function Name   : Display
#   Description     : Accept the number from user and print that number of "*" on Screen
#   Input           : 5
#   Output          : *     *       *       *       *
#   Author          : Sakshi Dnyaneshwar Mehetre
#   Date            : 01/01/26
#
###########################################################################################################

def Display(iNo):
    for i in range(iNo):
        print("*", end="   ")

def main():
    iValue = int(input("Enter Number : "))

    Display(iValue)

if __name__ == "__main__":
    main()