#############################################################################################################
#
#   Function Name   : Display
#   Description     : Write a program which display first 10 even number on screen
#   Output          : 2     4   6   8   10  12  14  16  18  20
#   Author          : Sakshi Dnyaneshwar Mehetre
#   Date            : 01/01/26
#
###########################################################################################################

def Display():
    for i in range(1, 11):
        print(i * 2, end="   ")

def main():
    Display()

if __name__ == "__main__":
    main()