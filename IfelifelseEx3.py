#     program that accept digits and print their name

n = int(input("Enter a number: "))
if n == 0:
    print("Zero")
if n == 1:
    print("One")
elif n == 2:
    print("Two")
elif n == 3:
    print("Three")
elif n == 4:
    print("Four")
elif n == 5:
    print("Five")
elif n == 6:
    print("Six")
elif n == 7:
    print("Seven")
elif n == 8:
    print("Eight")
elif n == 9:
    print("Nine")
elif n > 9:
    print("Positive Number")
elif n < 0 and n not in range(-1,-10,-1):
    print("Negative Number")
else:
    print("Negative Digit")