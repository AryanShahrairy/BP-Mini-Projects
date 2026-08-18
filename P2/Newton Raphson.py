import math

def f1(x):  return x * x - 2
def df1(x): return 2 * x

def f2(x):  return x ** 3 - 2
def df2(x): return 3 * (x ** 2)

def f3(x):  return x * math.sin(x) - 1
def df3(x): return math.sin(x) + x * math.cos(x)

def newton_raphson(func,dfunc,x00,itr_m,eps):
    itr = 0
    error = False
    while abs(func(x00)) > eps and itr < itr_m:
        if x00 != 0:
            x00 = x00 - (func(x00)/dfunc(x00))
        else:
            error = True
        itr += 1
    if error:
        print("The Derivative Of Function is Zero. ")
    else:
        print(f"{x00:.2f}")

eps = float(input())
itr_max = int(input())
x0 = float(input())

newton_raphson(f1,df1,x0,itr_max,eps)
newton_raphson(f2,df2,x0,itr_max,eps)
newton_raphson(f3,df3,x0,itr_max,eps)