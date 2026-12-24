a = int(input())


for i in range(a,0,-1):
    spaces = " " * (a - i)
    stars = "* " * i
    print(spaces + stars)


for i in range(2, a+1):
    spaces = " " * (a - i)
    stars = "* " * i
    print(spaces + stars)
    