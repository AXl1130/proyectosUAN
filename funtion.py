def imprimir_hola_mundo():
    print("hola mundo")
imprimir_hola_mundo() 
print()

# con parametro usando el ciclo for
def imprimir_hola_mundo(numero_veces):
    for num in range(numero_veces):
         print("hola mundo")
imprimir_hola_mundo(4) 
print()

# con parametro usando el ciclo while
def imprimir_hola_mundo(numero_veces):
    numero_actual=0
    while numero_actual < numero_veces :
         print("hola mundo")
         numero_actual+=1
imprimir_hola_mundo(400) 