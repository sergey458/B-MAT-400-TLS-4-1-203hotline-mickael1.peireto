def twoargs_f(sample, comb):
    if (sample < comb):
        print("Error: invalid arguments")
        return (84)
    print(comb, end='')
    print("-combinations of a set of size ",end='')
    print(sample, end=':\n')
    denominator_a = 1
    denominator_b = 1
    numerator = 1
    for i in range(1, sample + 1):
        numerator = numerator * i
    for i in range(1, comb + 1):
        denominator_a = denominator_a * i
    for i in range(1, sample - comb + 1):
        denominator_b = denominator_b * i
    print(numerator // (denominator_a * denominator_b))
    return (0)
