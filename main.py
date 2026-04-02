def factorial(x): #1
    if x<0:
        return print("invalid")
    if x==0:
       return 1
    return x*factorial(x-1)

term=lambda x, n:(x**n)/ factorial(n)
def exp_x(x,n):  #2
    total=0
    for i in range(n+1):
        total+=term(x,i)
    return total
print(exp_x(1,10))

result=0
def series(n): #3
    '''
   calculates the series recursively
   sign logic
   + if n is odd
   - if n is even
   the result is stored a global variable
    '''
    global result
    if n==0:
        return
    series(n-1)
    if n%2==0:
        result-=1/n
    else:
        result +=1/n

series(5)
print(result)




