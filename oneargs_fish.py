import time
import math

def display_list(list):
    count = 0
    for i in list:
        if count % 5 == 0:
            print()
        print(count, end='')
        print(" -> ", end='')
        
        print("{:.3f}".format(round(i, 3)), end='')
        count += 1
        if count % 5 != 0 and count != 51:
            print(end='\t')
        if count == 51:
            print()
    
def get_poisson(n, k, p):
    lambdA = n * p
    result =  math.pow(lambdA, k) * math.exp(-lambdA) / math.factorial(k)
    return result

def oneargs_fish_f(duree_appel):
#Get time start
    var_time_start = time.time()

#Display base message
    print("Poisson distribution:", end='')

#Create a list of 51 elements and initialize them to 0
    list = []
    for i in range(0, 51):
        list.append(0)

#Mathematical calculation into the list
    new_call_per_hour = 3500 / 8
    new_call_per_minute = new_call_per_hour / 60

    for i in range(0, 51):
        list[i] = get_poisson(new_call_per_minute * duree_appel, i, 1/60)

#Display the list with the requestted format
    display_list(list)

#Mathematical calculation for the overload
    var_overload = 0
    for i in range(26, 51):
        var_overload += list[i]
    var_overload *= 100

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
