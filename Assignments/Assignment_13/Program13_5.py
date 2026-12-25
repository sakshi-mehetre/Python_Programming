########################################################################################
#
#   Function Name   :   DisplayGrade
#   Description     :   Accepts marks and displays grade.
#   Date            :   25/12/26
#   Author          :   Sakshi Dnyaneshwar Mehetre
#
#########################################################################################

def DisplayGrade(iMarks):
    if(iMarks >= 75):
        return "Distinction"

    elif(iMarks >= 60):
        return "First Class"

    elif(iMarks >= 50):
        return "Second Class"

    else:
        return "Fail"

def main():
    iValue = int(input("Enter Your Marks : "))

    sRet = DisplayGrade(iValue)

    print("Your Grade is :", sRet)

if __name__ == "__main__":
    main()