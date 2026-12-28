###############################################################################
#
# Function Name : Product
# Description   : Accepts a list of numbers and returns the product of all elements
# Input         : List of integers
# Output        : Integer
# Author        : Sakshi Dnyaneshwar Mehetre
# Date          : 29/12/2026
#
###############################################################################

from functools import reduce

Product = lambda No1, No2: No1 * No2

def main():
    Data = [2,5,9,4,1]

    print("Input Data :",Data)

    rData = reduce(Product, Data)

    print("Product of element is : ",rData)

if __name__ == "__main__":
    main()