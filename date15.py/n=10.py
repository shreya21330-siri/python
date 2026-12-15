# n=5
# for i in range(n):
#     print("*"*i)

# n=5
# for i in range(n,0,-1):    (start,step)
#     print("*"*i)

# n=8
# for i in range(1,n):             (1 cuz it have to start with 1 n)
#     print(" "*(n-i)+"* "*i)  (space in start cuz we need space)

# n=8
# for i in range(n,0,-1):            start=n,stop=0,step=-1
#     print(" "*(n-i)+"* "*i) 

# n=10
# for i in range(n):
#     print(" "*(n-i)+"* "*i)
# for i in range(n-2,0,-1):              we took n-2 cuz we get 2 same line if we take n-1
#     print(" "*(n-i)+"* "*i)

n=5
for i in range(n):
    for j in range(n):
        if i==0 or i==n-1 or j==0 or j==n-1:
            print("*")
        else:
            print(".")