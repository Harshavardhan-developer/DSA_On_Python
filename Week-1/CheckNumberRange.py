num = int(input("Enter a number: "))

if num >= 1 and num <= 50:
    print(f"{num} is within the range of 1 to 50.")
elif num > 50 and num <= 100:
    print(f"{num} is within the range of 51 to 100.")
else:
    print(f"{num} is outside the range of 1 to 100.")