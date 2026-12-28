###############################################################################
#
# Function Name : Even
# Description   : Accepts a list of numbers and returns a list of even numbers
# Input         : List of integers
# Output        : List of integers
# Author        : Sakshi Dnyaneshwar Mehetre
# Date          : 29/12/2026
#
###############################################################################

Even = lambda No : (No % 2) == 0

def main():
    Data = [1,2,3,4,5,6,7,8]

    print("Input Data :",Data)

    fData = list(filter(Even, Data))

    print("Data After filter : ",fData)

if __name__ == "__main__":
    main()