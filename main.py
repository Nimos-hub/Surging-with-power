#"Power of two check"
n=int(input("Enter a number to check:"))
if n>0 and (n&(n-1))==0:
    print(n,"is a power of two.")
else:
    print(n,"is not a power of two.")

#Power of four check
if n>0 and (n&(n-1))==0 and n%3==1:
    print(n,"is also a power of four.")
else:
    print(n,"is not a power of four.")
