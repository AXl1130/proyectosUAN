my_dict = {"name":"charles ", "age ":20,}

# solo muestra el name
for key in my_dict.keys():
     print(key)
print()
# solo muestra la contraseña
for value in my_dict.values():
     print(value)
print()
# con esto muestra el name y la contraseña
for key, value in my_dict.items():
    print(f"{key} = {value}")