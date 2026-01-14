import random
rand_list = [random.randint(1,20) for i in range(20)] 
print(rand_list)

list_comprehension_below_10 = [i for i in rand_list if i<10]
print(list_comprehension_below_10)

filtered_lst = list(filter(lambda x: x<10, rand_list))
print(filtered_lst)