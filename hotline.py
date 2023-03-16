##
## EPITECH PROJECT, 2023
## B-MAT-400-TLS-4-1-202unsold-mickael1.peireto
## File description:
## unsold
##

import sys
from twoargs import twoargs_f
from oneargs import oneargs_f


def print_help():
    print("USAGE")
    print("\t./203hotline [n k | d]")
    print("")
    print("DESCRIPTION")
    print("\tn\tn value for the computation of C(n, k)")
    print("\tk\tk value for the computation of C(n, k)")
    print("\td\taverage duration of calls (in seconds)")

def errorhandling():
    if len(sys.argv) != 2 and len(sys.argv) != 3:
        print("Error: invalid number of arguments")
        return (84)
    for i in range(1, len(sys.argv)):
        if sys.argv[i].isdigit() == False:
            print("Error: invalid arguments")
            return (84)
    if len(sys.argv) == 2:
        if int(sys.argv[1]) == 0:
            print("Error: invalid arguments")
            return (84)
    return (0)

def main_hotline():
    if len(sys.argv) == 2:
        oneargs_f(int(sys.argv[1]))
    elif len(sys.argv) == 3:
        twoargs_f(int(sys.argv[1]), int(sys.argv[2]))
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
