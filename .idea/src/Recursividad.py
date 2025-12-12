def fibonacci (a):
    if(a==10):
        a=10
    else:
        a+=fibonacci(a+1)
    return a

print(fibonacci(2))