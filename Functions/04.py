n = int(input("Enter a number: "))

def sum(n):
    if n == 0:
        return 0
    else:
        return n + sum(n-1)
    
print("The sum of first ", n, " natural numbers is: ", sum(n))    