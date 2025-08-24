def filter_and_sort(num):
    list=[]
    for s in num:
        if s % 2==0:
            list.append(s)
    return sorted(list)
        

num=[n for n in range (1, 8)]
print(filter_and_sort(num))
