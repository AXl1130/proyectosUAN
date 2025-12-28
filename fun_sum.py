def suma(a,b):
    resul = a+b
    return resul
print(suma(4,5))

print()

# funcion global 
# funcion calcular notas
def calcular_notas(notas):
    total=0
    for nota in notas:
        total+=nota
    return total


def calcular_promedio_notas(notas):
    total=calcular_notas(notas)
    promedio = total/ len(notas)
    return promedio
print(calcular_promedio_notas([9,10,45]))


# funcion local 

