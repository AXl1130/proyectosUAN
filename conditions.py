age = int(input("ingrese su edad:  "))
if age<0:
    print("tu edad no es valida")

elif age>=18:
    print("eres mayor de edad ")
    if age>=60:
        print("ademas, eres un adulto mayor")
        if age>=100:
            print("tienes un siglo de vida!")
        elif age>=30:
            print("eres de mediana edas") 
               
else: 
    print("eres menor de edad")                    