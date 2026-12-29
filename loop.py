"""a = "mayankkkkkkkk"
for i in range(len(a)):
    print(a[i])"""

#accept a integer and print hello world n times
#n = int(input("enter a number :-"))
#for i in range(n):
#    print(i)

#print table of a number
#n = int(input("enter a number :-"))
#for i in range(1,11):
#    print(f"{n} * {i} = {n*i} ")

#sum upto n number
#n = int(input("enter a number :-"))
#sum = 0
#for i in range(1,n+1):
 #   sum +=i
#print(sum)

#Print factorial


#factorial = 1
#for i in range(1,6):
#    factorial = factorial*i

#print(factorial)        
    
# Print all factor of a number

#num = 12
#for i in range(1,num+1):
 #   if num%i ==0:
  #      print(i)

#take a natural number and find sum of even and odd number 
# 
n = int(input("enter a number :-"))
sum_even =0
sum_odd  =0

for i in range(1,n+1):
    if i%2==0:
        sum_even +=i
    else:
        sum_odd +=i
print(f"sum of even number is {sum_even} and sum of odd number is {sum_odd}")        