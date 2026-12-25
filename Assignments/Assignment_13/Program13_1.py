########################################################################################
#
#   Function Name   :   AreaRectangle
#   Description     :   Accepts length and width of rectangle and prints area.
#   Input           :   10 , 5
#   Output          :   50
#   Date            :   25/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#########################################################################################


def AreaRectangle(iLength, iWidth):
    iArea = iLength * iWidth
    return iArea


def main():
    iValue1 = int(input("Enter Length :"))
    iValue2 = int(input("Enter Width : "))

    iRet = AreaRectangle(iValue1, iValue2)

    print("Area of Rectangle :",iRet)

if __name__ == "__main__":
    main()