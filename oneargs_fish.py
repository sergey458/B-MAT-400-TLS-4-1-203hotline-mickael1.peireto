import time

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
            
def oneargs_fish_f(duree_appel):
#Get time start
    var_time_start = time.time()

#Display base message
    print("Poisson distribution:")

#Create a list of 51 elements and initialize them to 0
    list = []
    for i in range(0, 51):
        list.append(0)

#Mathematical calculation into the list
    #Not done yet

#Display the list with the requestted format
    display_list(list)

#Mathematical calculation for the overload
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
    print(round(var_time_end - var_time_start, 2), end='')
    print(" ms")
