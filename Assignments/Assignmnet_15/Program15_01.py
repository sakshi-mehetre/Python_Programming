################################################################
#
#   Function Name   : Square
#   Description     : Accepts a list of numbers and returns a list of their squares
#   Input           : List of integers
#   Output          : List of integers
#   Author          : Sakshi Dnyaneshwar Mehetre
#   Date            : 29/12/26
#
################################################################

Square = lambda No : No * No

def main():
    Data = [1,2,3,4,5]

    print("Input Data :",Data)

    mData = list(map(Square, Data))

    print("Data After Map : ",mData)

if __name__ == "__main__":
    main()