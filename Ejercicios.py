import math

def suma(c1,c2):    
    real = c1[0] + c2[1]
    imaginaria = c1[0] + c2[1]

    return (real, imaginaria)

print(suma((3,-2), (4,5)))

def multiplicacion(c1,c2):
    real = (c1[0]*c2[0]) - (c1[1] * c2[1])
    imaginaria = (c1[0] * c2[1]) + (c2[0] * c1[1])

    return (real,imaginaria)

print(multiplicacion((3,-2),(4,5)))


