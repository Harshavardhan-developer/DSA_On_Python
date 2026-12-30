num = int((input()))

x  = 0

while num != 0:
    
    last_digit = num % 10  
    x = x * 10 + last_digit
    num = num // 10
    
print(x)

