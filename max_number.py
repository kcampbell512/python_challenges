def find_max(list):
    max = list[0]
    for a in list:
        if a > max:
            max = a 
    return max

print(find_max([4, 9, 1, 17, 2]))
print(find_max([-5, -9, -2, -12]))
print(find_max([2, -2]))



