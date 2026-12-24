num = int(input("Enter your marks: "))

if num >= 90:
    print(f"{num} is an A grade.")
elif num >=80 and num < 90:
    print(f"{num} is a B grade.")
elif num >=70 and num < 80:
    print(f"{num} is a C grade.")
elif num >=60 and num < 70:
    print(f"{num} is a D grade.")
else:
    print(f"{num} is an F grade.")