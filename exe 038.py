#=======================
# Comparing numbers
#=======================

#Colors

RED = '\033[31m'
GREEN = '\033[32m'
TITLE_STYLE = '\033[1;97;34m'  
RESET = '\033[0m'

# Main function
def main():
    print(f"{TITLE_STYLE}Welcome to the number comparison program! {RESET}")

    n1 = int(input(f" Enter the firts number: "))
    n2 = int(input(f" Enter the second number: "))
    if n1 > n2:
        print(f'{GREEN}The first value >{n1}< is greater than the second!{RESET}')
    elif n2 > n1:
        print(f'{GREEN}The second value >{n2}< is greater than the first!{RESET}')
    else:
        print(f'{RED}The values are equal!{RESET}')


if __name__ == "__main__":
    main()