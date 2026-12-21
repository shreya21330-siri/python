# 101
#    1*2^0=1
#   0*2^1=0               1+4=5 for 5 binary code is 101
#   1*2^2=4


# n=int(input("Enter the binary number"))             eg--101 the above one
# sum=0                         sum=0 cuz we have ntg right now
# i=0
# while n>0:                   101>0 yes so we will do 101/10
#     digit=n%10
#     sum=sum+digit*(2**i)   0+1*2^0=1,1+0*2^1=1,1+1*2^2=5  digit we take s from that 101    
#     n=n//10
#     i=i+1                0+1=1 so now this 1 will go to i and now i=1 and in sum also its 1 and than again we do in sum
# print(sum)


# n=int(input("Enter the number"))  
# temp=n        we take it has temporary variable so that it will not get confused which to take and which to not take
# sum=0
# power=len(str(temp))   we take len cuz we want to know how many digits are there in the number so that we can do power of that digit
# while temp>0:
#     digit=temp%10
#     sum=sum+digit**power 
#     temp=temp//10   
# if sum==n:
#     print("armstrong number")
# else:
#     print("not armstrong number")


# n=int(input("Enter the number"))
# temp=n
# sum=0
# while temp>0:
#     digit=temp%10
#     fact=1
#     for i in range(1,digit+1):  
#      fact =fact*i
#     sum=sum+fact
#     temp=temp//10       
# if sum==n:
#     print("strong number")
# else:
#     print("not strong number")

