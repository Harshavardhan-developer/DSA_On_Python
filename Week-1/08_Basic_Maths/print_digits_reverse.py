# Comments

# This program prints the digits of a given integer in reverse order.

num = int((input()))

count = 0

while num != 0:
    
    last_digit = num % 10
    num = num // 10
    
    print(last_digit)

