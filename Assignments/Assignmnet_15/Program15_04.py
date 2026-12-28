###############################################################################
#
# Function Name : Addition
# Description   : Accepts a list of numbers and returns the addition of all elements
# Input         : List of integers
# Output        : Integer
# Author        : Sakshi Dnyaneshwar Mehetre
# Date          : 29/12/2026
#
###############################################################################

from functools import reduce

Addition = lambda No1, No2: No1 + No2

def main():
    Data = [1,2,3,4,]

    print("Input Data :",Data)

    rData = reduce(Addition, Data)

    print("Addition is : ",rData)

if __name__ == "__main__":
    main()