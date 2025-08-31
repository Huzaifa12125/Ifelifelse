#     program that accept digits and print their name

d={1:"One",2:"Two",3:"Three",4:"Four",5:"Five",6:"Six",7:"Seven",8:"Eight",9:"Nine",0:"Zero"}
n=int(input("Enter a number: "))
res = d.get(n) if 0 < n < 9 else "positive Number" if n > 0 \
else "negative Number" if (n < 0) and (n not in range(-1,-10,-1))\
    else "zero" if n == 0 else "Negative Digit"
print(res)
