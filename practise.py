
#n = int(input("enter a number"))
#for i in range(n,0,-1):
#    print(i)


#Take number as input and print table

#n = int(input("enter a number"))
#for i in range(1,11):
#    print(f"{n} * {i} = {n*i} ")


#sum upto n numbers
#n = int(input("enter a number"))
#sum = 0
#for i in range(1,n+1):
#    sum = sum+i
#    print(f"the sum of total number = {sum} ")

#factorial of a number

#n = int(input("enter a number"))
#factorial = 1
#for i in range(1,n+1):
#    factorial = factorial*i
#    print(factorial)


# sum of all even and odd number
n = int(input("enter a number"))

sum_even = 0
sum_odd = 0
for i in range(1, n+1):
    if i%2==0:
        sum_even += i
    else:
        sum_odd +=i  
    print(f"the sum of even and odd are {sum_even} {sum_odd}")    





