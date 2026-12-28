###############################################################################
#
# Function Name : Divisible
# Description   : Accepts a list of numbers and returns numbers divisible by both 3 and 5
# Input         : List of integers
# Output        : List of integers
# Author        : Sakshi Dnyaneshwar Mehetre
# Date          : 29/12/2026
#
###############################################################################

Divisible = lambda No : (No % 3) == 0 and No % 5 == 0

def main():
    Data = [10, 15, 20, 30, 35, 45, 50, 60]

    print("Input Data :",Data)

    fData = list(filter(Divisible, Data))

    print("Data After filter : ",fData)

if __name__ == "__main__":
    main()