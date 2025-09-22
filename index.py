def right_set_bit_position(n):
    if n == 0:
        return -1
    
    right_set_bit = n & -n
    
    position = 1
    while right_set_bit > 1:
        right_set_bit >>= 1
        position += 1
    
    return position

num = int(input("Enter a number: "))
position = right_set_bit_position(num)

if position == -1:
    print("There are no set bits in the number.")
else:
    print(f"Position of the first set bit: {position}")
