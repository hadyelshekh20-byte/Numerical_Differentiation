def f(x):
    return -0.1*x**4 - 0.15*x**3 - 0.5*x**2 - 0.25*x + 1.2

x, true = 0.5, -0.9125
for h in [0.5, 0.25]:
    F = (f(x+h)-f(x))/h
    B = (f(x)-f(x-h))/h
    C = (f(x+h)-f(x-h))/(2*h)
    print('h =', h)
    for d in [F, B, C]:
        error = abs((true-d)/true)*100
        print(round(d, 6), round(error, 2))



import math

def f(x):
    return x**math.cos(x)

def phi(x, h):
    return (f(x+h)-f(x-h))/(2*h)

x, h = 0.6, 0.1
D00 = phi(x,h)
D10 = phi(x,h/2)
D20 = phi(x,h/4)
D11 = (4*D10-D00)/3
D21 = (4*D20-D10)/3
D22 = (16*D21-D11)/15
print(round(D22, 5))