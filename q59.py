numbers=[5,10,15,20,25,30,35,56,23,58]

def check(x):
    return x % 5 == 0

result=list(filter(check,numbers))
print(result)