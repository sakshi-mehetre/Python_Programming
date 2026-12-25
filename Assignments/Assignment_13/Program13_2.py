########################################################################################
#
#   Function Name   :   AreaCircle
#   Description     :   Accepts radius of circle and prints area of circle.
#   Input           :   5
#   Output          :   78.5
#   Date            :   25/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#########################################################################################

def AreaCircle(iRadius):
    fArea = 3.14 * iRadius * iRadius
    return fArea

def main():
    iValue = float(input("Enter Radius : "))

    fRet = AreaCircle(iValue)

    print("Area of Circle is :", fRet)

if __name__ == "__main__":
    main()