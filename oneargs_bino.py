import time
import math

def display_list(list):
    count = 0
    s = 0
    SommeE = 0
    enSurcharge = 0
    compteur = 0
    for i in list:
        compteur += 1
        if count % 5 == 0:
            print()
        print(count, end='')
        print(" -> ", end='')
        SommeE += i
        if (compteur > 26):
            enSurcharge += i
        print("{:.3f}".format(round(i, 3)), end='')
        count += 1
        if count % 5 != 0 and count != 51:
            print(end='\t')
        if count == 51:
            print()
    return [SommeE, enSurcharge]


            
def oneargs_bino_f(duree_appel):
#Get time start
    var_time_start = time.time()

#Display base message
    print("Binomial distribution:", end='')

#Create a list of 51 elements and initialize them to 0
    list = []
    p = duree_appel / (8 * 60 * 60)
    pX = 0
    for i in range(0, 51):
        pX =  math.comb(3500, i) * p**i * (1 - p)**(3500-i)
        list.append(pX)

#Mathematical calculation into the list
    #Not done yet

#Display the list with the requestted format
    SomSur = display_list(list)

#Mathematical calculation for the overload
    try:
        var_overload = SomSur[1] / SomSur[0] * 100
    except ZeroDivisionError:
        var_overload = 0
    #Not done yet

#Display the overload
    print("Overload: ", end='')
    print(round(var_overload, 1), end='')
    print("%")

#Get time end
    var_time_end = time.time()

#Display computation time
    print("Computation time: ", end='')
    print(round((var_time_end - var_time_start) * 1000, 2), end='')
    print(" ms")
