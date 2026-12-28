###############################################################################
#
# Function Name : Minimum
# Description   : Accepts a list of numbers and returns the Minimum element
# Input         : List of integers
# Output        : Integer
# Author        : Sakshi Dnyaneshwar Mehetre
# Date          : 29/12/2026
#
###############################################################################

from functools import reduce

Minimum = lambda No1, No2: No1 if No1 < No2 else No2

def main():
    Data = [2,5,9,4,1]

    print("Input Data :",Data)

    rData = reduce(Minimum, Data)

    print("Minimum element is : ",rData)

if __name__ == "__main__":
    main()