numbers=[50,60,70,80,110,150,890]

def check(x):
    return x>50

result=list(filter(check,numbers))
print(result)