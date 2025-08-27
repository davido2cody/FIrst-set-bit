def rightmost_set_bit(n):
    if n == 0:
        return "No set bits (number is 0)"
    return n & -n

# take input
num = int(input("Enter a number: "))
print("Rightmost set bit:", rightmost_set_bit(num))
