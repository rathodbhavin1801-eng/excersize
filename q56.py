numbers=[2,4,6,8,10]

def cube(x):
    return x*x*x

result=list(map(cube, numbers))

print(result)