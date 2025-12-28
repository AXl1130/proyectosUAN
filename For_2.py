my_list = ["charles",20,19.5,True,None,]

for element in my_list:
    if  ( (isinstance(element,int) and element is 20) or (isinstance(element,bool) and element is True) ):
        print(f"Encontre el {type(element)} {element}")
        break

