def fibonacci(n):
    dp=[0]*(n+1)
    dp[0]=0
    dp[1]=1
    for i in range(2,n+1):
        dp[i]=dp[i-1]+dp[i-2]
    return dp
print(fibonacci(5))
print(fibonacci(8))



#a person want to go by stair by 1steps/2steps at a time--------->same fibonacci series

def fibonacci(n):
    dp=[0]*(n+1)
    dp[0]=1
    dp[1]=1
    for i in range(2,n+1):
        dp[i]=dp[i-1]+dp[i-2]
    return dp[5]
print(fibonacci(5))
print(fibonacci(8))
