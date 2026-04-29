#!/usr/bin/env python3
import math, sys

def new_arithmetic_mean(n, mean, new_value):
    calcul = (n * mean + new_value) / (n + 1)
    return calcul

def actual_root_mean_square(n, arithmetic_mean, sd):
    calcul_in_root = arithmetic_mean**2 + sd**2
    calcul_with_root = math.sqrt(calcul_in_root)
    return calcul_with_root

def new_root_mean_square(n, actual_rms, new_value):
    calcul_in_root = (n * actual_rms**2 + new_value**2) / (n + 1)
    calcul_with_root = math.sqrt(calcul_in_root)
    return calcul_with_root

def new_harmonic_mean(n, h, new_value):
    calcul = (n + 1) / ((n / h) + (1 / new_value))
    return calcul

def new_standard_deviation(new_root_mean_square, new_am):
    calcul_variance = (new_root_mean_square**2) - (new_am**2)
    calcul_standard_deviation = math.sqrt(calcul_variance)
    return calcul_standard_deviation

def check_arg(string):
    if string.lstrip('-').isnumeric():
        return True
    else:
        return False

def handle_error():
    sys.stderr.write("Try: ./104neutrinos -h\n")
    sys.exit(84)

def help_message():
    print("USAGE\n    ./104neutrinos n a h sd\n\nDESCRIPTION\n    n      number of values\n    a      arithmetic mean\n    h      harmonic mean\n    sd     standard deviation\n")

def main():
    args = sys.argv[1:]

    if (len(args) == 1) and (args[0] == "-h"):
        help_message()
        sys.exit(0)
    if (len(args) != 4):
        sys.stderr.write("Try: ./104neutrinos -h\n")
        sys.exit(84)
    if (check_arg(args[0]) and check_arg(args[1]) and check_arg(args[2]) and check_arg(args[3])) == False:
        handle_error()
    n = int(args[0])
    a = int(args[1])
    h = int(args[2])
    sd = int(args[3])
    if (n <= 0) or (h == 0):
        handle_error()
    while True:
        value = input("Enter next value: ")
        if (value == "END"):
            sys.exit(0)
        if (check_arg(value) == False):
            handle_error()
        int_value = int(value)
        if (int_value == 0):
            handle_error()
        n += 1
        actual_rms = actual_root_mean_square(n - 1, a, sd)
        a = new_arithmetic_mean(n - 1, a, int_value)
        rms = new_root_mean_square(n - 1, actual_rms, int_value)
        h = new_harmonic_mean(n - 1, h, int_value)
        sd = new_standard_deviation(rms, a)
        if (sd < 0):
            handle_error()
        print("    ", "Number of values:  ", n)
        print("    ", "Standard deviation:",format(sd, '.2f'))
        print("    ", "Arithmetic mean:   ",format(a, '.2f'))
        print("    ", "Root mean square:  ",format(rms, '.2f'))
        print("    ", "Harmonic mean:     ",format(h, '.2f'))

if __name__ == "__main__":
    main()
