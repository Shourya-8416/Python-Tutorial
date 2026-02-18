n = int(input("Enter a number: "))

def pattern(n):
    for i in range(n, 0, -1):
        print("* " * i )
pattern(n)        