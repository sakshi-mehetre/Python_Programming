###############################################################################
#
# Function Name : EvenCount
# Description   : Accepts a list of numbers and returns the count of even numbers
# Input         : List of integers
# Output        : Integer
# Author        : Sakshi Dnyaneshwar Mehetre
# Date          : 29/12/2026
#
###############################################################################


EvenCount = lambda No : No % 2 == 0

def main():
    Data = [1,2,3,4,5,6,7,8]

    print("Input Data :",Data)

    fData = len(list(filter(EvenCount, Data)))

    print("Count of even number is : ",fData)

if __name__ == "__main__":
    main()