from math import sqrt
number = int(input("Please enter a number:" ))
if number < 1:
    for i in range(2,int(sqrt(number))+1):
        if(number%i==0):
            print(str(number) + "is not a prime number")
            break
    else:
        print(str(number) + "is a prime number")
else:
    print(str(number) + "is not a prime number")


