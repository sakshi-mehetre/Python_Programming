###############################################################################
#
# Function Name : String
# Description   : Accepts a list of strings and returns strings having length greater than 5
# Input         : List of strings
# Output        : List of strings
# Author        : Sakshi Dnyaneshwar Mehetre
# Date          : 29/12/2026
#
###############################################################################

String = lambda Name : len(Name) > 5

def main():
    Data = ["Python", "Java", "C", "Programming", "Hello", "Computer"]

    print("Input Data :",Data)

    fData = list(filter(String, Data))

    print("String having length greater than 5 are : ",fData)

if __name__ == "__main__":
    main()