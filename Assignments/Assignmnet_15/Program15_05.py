###############################################################################
#
# Function Name : Maximum
# Description   : Accepts a list of numbers and returns the maximum element
# Input         : List of integers
# Output        : Integer
# Author        : Sakshi Dnyaneshwar Mehetre
# Date          : 29/12/2026
#
###############################################################################

from functools import reduce

Maximum = lambda No1, No2: No1 if No1 > No2 else No2

def main():
    Data = [1,5,9,4]

    print("Input Data :",Data)

    rData = reduce(Maximum, Data)

    print("maximum element is : ",rData)

if __name__ == "__main__":
    main()