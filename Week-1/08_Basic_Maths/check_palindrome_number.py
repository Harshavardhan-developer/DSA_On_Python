num = int((input()))

n = num

x  = 0

while num != 0:
    
    last_digit = num % 10
    x = x * 10 + last_digit
    num = num // 10
    
if n == x:
    print("Palindrome")
else:
    print("Not Palindrome")

