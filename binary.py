def num_to_bin(num,size):
    list1=[0] * size
    count =0
    size = size-1
    while size>=0:
        if num >= 2 ** size:
            list1[count] = 1
            num = num - 2 ** size
            count +=1
            size-=1
        else:
            size-=1
            count+=1
    if num != 0 :return "illegal"
    return list1




def num_to_negative_bin(num, size):
    bin_number = num_to_bin(num, size)
    if bin_number == "illegal": return "illegal"
    for i in range(len(bin_number)):
        if bin_number[i]== 1 : bin_number[i] = 0
        else: bin_number[i] = 1
    rev = bin_number[::-1]
    for i in range(len(rev)):
        if rev[i]== 0:
            rev[i] = 1
            break
        elif rev[i] == 1: rev[i]=0
    return rev[::-1]


print(num_to_bin(16,4))
print(num_to_negative_bin(16,8))


