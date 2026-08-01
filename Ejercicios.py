import math

def suma(c1,c2):    
    real = c1[0] + c2[1]
    imaginaria = c1[0] + c2[1]

    return (real, imaginaria)

print(suma((3,-2), (4,5)))
print(suma((7,1),(3,-6)))

def resta(c1,c2):
    real = (c1[0]-c2[0])
    imaginaria = (c1[1]-c2[1])

    return (real,imaginaria)

print(resta((3,-2),(4,5)))
print(resta((7,1),(3,-6)))

def multiplicacion(c1,c2):
    real = (c1[0]*c2[0]) - (c1[1] * c2[1])
    imaginaria = (c1[0] * c2[1]) + (c2[0] * c1[1])

    return (real,imaginaria)

print(multiplicacion((3,-2),(4,5)))
print(multiplicacion((10,2),(1,6)))

def division(c1,c2):
    real = (c1[0]*c2[0] + c1[1]*c2[1]) / (c2[0]*c2[0] + c2[1]*c2[1])
    imaginaria = (c1[1]*c2[0] - c1[0]*c2[1]) / (c2[0]*c2[0] + c2[1]*c2[1])
    return (real, imaginaria)

print(division((3,-2),(4,5)))
print(division((15,9),(7,12)))

def modulo(c2):
    real = math.sqrt(c2[0]*c2[0] + c2[1]*c2[1])

    return(real)

print(modulo((3,-2)))
print(modulo((7,1)))


def conjugado(c1):
    real = c1[0]
    imaginaria = -c1[1]

    return (real,imaginaria)


print(conjugado((3,-2)))
print(conjugado((7,1)))

def fase(c1):
    real = c1[0]
    imaginaria = c1[1]
    fase = math.atan2(imaginaria,real)

    return(fase)

print(fase((3,-2)))
print(fase((7,1)))

def polar_a_cartesiano(c1):
    real = modulo(c1) * math.cos(fase(c1))
    imaginaria = modulo(c1) * math.sin(fase(c1))

    return (real,imaginaria)

print(polar_a_cartesiano((3,-2)))
print(polar_a_cartesiano((7,1)))

def cartesiano_a_polar(c1):
    real = c1[0]
    imaginaria = c1[1]
    modulo = math.sqrt(real*real + imaginaria*imaginaria)
    fase = math.atan2(imaginaria,real)

    return (modulo,fase)

print(cartesiano_a_polar((3,-2)))
print(cartesiano_a_polar((7,1)))


