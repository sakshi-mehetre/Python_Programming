#############################################################################################################
#
#   Function Name   : Display
#   Description     : Write a program which Accept name from user and display length of its name
#   Input           : Marvellous
#   Output          : 10
#   Author          : Sakshi Dnyaneshwar Mehetre
#   Date            : 01/01/26
#
###########################################################################################################

def Display(iName):
    print("Length of Name :", len(iName))

def main():
    sName = input("Enter Name : ")

    Display(sName)

if __name__ == "__main__":
    main()