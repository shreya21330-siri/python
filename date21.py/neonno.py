# square a number and sum of the squares of digits of a number is same as the number itself then it is called neon number
# 9*9=81 and sum of 81=8+1=9 so 9 is neon number
# n=int(input("Enter the number"))
# sqaure=n**2            we have to do sqaure first step so this
# sum=0                  
# while sqaure>0:        81>0 yes so we will do 81/10    
#     digit=sqaure%10     modules is used cuz we get reminder      81%10=1 reminder is 1 so we take that 1 and add it to sum and then we do 81//10=8 so now we take 8 and add it to sum and then we do 8//10=0 so now we will stop the loop
#     sum=sum+digit
#     sqaure=sqaure//10   
# if sum==n:
#     print("neon number")
# else:
#     print("not neon number")

# reverse a number and check whether it is palindrome or not 
# eg--2345
# n=int(input("Enter the number"))
# temp=n
# reverse=0
# while n>0:
#     digit=n%10   we do n% of 10 to extract the last digit of the number
#     reverse=reverse*10+digit       0*10+5 5 is the last number or reminder of the number     
#     n=n//10    we do floor division cuz we dont want decimal value we want only integer value so we do floor division
# print(reverse)

# spy number is a number which is equal to sum of its digits and product of its digits
# eg==1124=1+1+2+4=8 and 1*1*2*4=8 so 1124 is spy number

# n=int(input("Enter the number"))
# sum=0
# product=1        product=1 1 cuz if we take 0 anything multipy by 0 is 0 so we use 1
# while n>0:
#     digit=n%10        
#     sum=sum+digit
#     product=product*digit
#     n=n//10
# if sum==product:
#     print("spy number")
# else:
#     print("not spy number")
