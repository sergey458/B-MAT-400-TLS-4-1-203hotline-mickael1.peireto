##
## EPITECH PROJECT, 2023
## B-MAT-400-TLS-4-1-202unsold-mickael1.peireto
## File description:
## unsold
##

import sys

def print_help():
    print("USAGE")
    print("\t./202unsold a b")
    print("")
    print("DESCRIPTION")
    print("\ta\tconstant a")
    print("\tb\tconstant b")

def errorhandling():
    return (0)

def main_hotline():
    return (0)

def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "-h":
        print_help()
        return (0)
    if errorhandling() == 84:
        return (84)
    main_hotline()
    return (0)

exit (main())
