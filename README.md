# Fundamentos de Python — Prácticas UAN

Colección de mis **ejercicios iniciales de fundamentos de Python** realizados en la Universidad Antonio Nariño.  
No es una librería ni un proyecto en producción: es un repositorio de aprendizaje y práctica básica.

---

## Requisitos

- **Python 3.8 o superior** (solo usa la biblioteca estándar: `typing` en `Area.py`).
- No requiere instalar paquetes externos (`pip`) ni configurar variables de entorno.

## Cómo ejecutar cualquier ejercicio

Desde la carpeta raíz del repositorio:

```bash
python <nombre-del-archivo>.py
```

En Windows, si `python` no funciona, usa `py <nombre-del-archivo>.py`.

Ejemplos sin entrada por teclado (16 de los 17 scripts se ejecutan directamente):

```bash
python Area.py
python For.py
python diccionary_v2.py
python fun_sum.py
```

Script interactivo (pide datos por consola):

```bash
python conditions.py
```

---

## Contenido del repositorio

Los 17 archivos están agrupados según el concepto de Python practicado.

### Condicionales y control de flujo

| Archivo | Qué hace | Entrada (`input`) | Estado |
|---|---|---:|---|
| `conditions.py` | Clasifica una edad ingresada por consola en distintos rangos | Sí | Con bug conocido* |
| `For.py` | Recorre una lista con `for` y luego con `enumerate` para mostrar índice y valor | No | Funcional |
| `For_2.py` | Recorre una lista mixta usando `isinstance` y sale con `break` al encontrar `20` o `True` | No | Funcional (con warning)* |
| `While.py` | Ciclo `while` básico que imprime los números del `0` al `4` | No | Funcional |
| `continue.py` | Cinco ejemplos de `continue` en ciclos `for` con distintos operadores (`==`, `<=`, `>=`, `>`, `<`) | No | Funcional (con detalle)* |
| `while_cont.py` | Ejemplo de `continue` en un ciclo `while` omitiendo el valor `5` | No | Funcional (con detalle)* |
| `Pass.py` | Ejemplo de `pass` dentro de un ciclo `for` del `0` al `10` | No | Funcional (con detalle)* |
| `while_pass.py` | Ejemplo de `pass` dentro de un ciclo `while` del `1` al `10` | No | Funcional (con detalle)* |

### Tipos de datos y colecciones

| Archivo | Qué hace | Entrada (`input`) | Estado |
|---|---|---:|---|
| `list.py` | Crea una **tupla** (no una lista), la imprime y muestra el elemento en la posición `2` | No | Funcional (con detalle)* |
| `tuble.py` | Crea una tupla de frutas, imprime el elemento en la posición `2` y su tipo (`tuple`) | No | Funcional (nombre con errata)* |
| `set.py` | Muestra un conjunto (`set`) con un elemento duplicado (`"coco"`) y su tipo | No | Funcional |
| `diccionary.py` | Crea un diccionario de notas, imprime su tipo y accede al valor de una clave | No | Funcional |
| `diccionary_v2.py` | Recorre un diccionario usando `.keys()`, `.values()` e `.items()` | No | Funcional (con detalle)* |
| `noneType.py` | Muestra el tipo de `None` y la diferencia entre `(10,)` (`tuple`) y `(10)` (`int`) | No | Funcional |

### Funciones

| Archivo | Qué hace | Entrada (`input`) | Estado |
|---|---|---:|---|
| `funtion.py` | Ejemplos de función sin parámetros y con parámetro usando `for` y `while` | No | Funcional (con detalle)* |
| `fun_sum.py` | Define `suma`, `calcular_notas` y `calcular_promedio_notas` y muestra sus resultados | No | Funcional |
| `Area.py` | Calcula el área de rectángulos a partir de una lista de tuplas, con docstring, type hints y `if __name__ == "__main__":` | No | Funcional (con detalle)* |

---

## *Detalles conocidos (por ser código inicial)

Los scripts se conservan tal como fueron escritos durante el aprendizaje. Estos son los errores y detalles detectados si deseas ejecutarlos o repasarlos:

- **`conditions.py`:** la condición `elif age>=30:` está anidada dentro de `if age>=60:`, por lo que para edades de `60` a `99` imprime `"ademas, eres un adulto mayor"` **y** `"eres de mediana edas"` (con errata); para edades entre `30` y `59` nunca entra en esa rama.
- **`For_2.py`:** usa el operador de identidad `is` con literales (`element is 20`, `element is True`) en lugar de `==`. En Python 3.12 emite `SyntaxWarning: "is" with 'int' literal`.
- **`continue.py`:** la sección impresa como `"aqui con >5"` realmente usa la condición `if i < 5:`.
- **`while_cont.py`:** el docstring dice *"si la variable i es 3"*, pero el código omite `i == 5`.
- **`Pass.py` y `while_pass.py`:** los comentarios indican *"aqui se va Omitir la iteración"*, pero `pass` no omite iteraciones (`Pass.py` imprime `5` y `while_pass.py` imprime `1`). Además, en `while_pass.py` el comentario menciona `5` aunque la condición compara `i == 1`.
- **`list.py`:** pese al nombre del archivo, define una tupla con paréntesis (`("mango","coco","fresa")`), no una lista (`[...]`), duplicando el ejemplo de `tuble.py`.
- **`diccionary_v2.py`:** los comentarios se refieren a `"contraseña"`, aunque los valores del diccionario son `name` y `age`; además, la clave `"age "` tiene un espacio al final.
- **`funtion.py`:** redefine el mismo nombre `imprimir_hola_mundo` tres veces (cada definición sobrescribe la anterior) y la última imprime `"hola mundo"` **400 veces**.
- **`Area.py`:** su docstring indica ejecutar `python area.py` en minúsculas; en sistemas sensibles a mayúsculas el archivo real es `Area.py`.
- **Nombres de archivo:** algunos mezclan mayúsculas y minúsculas (`Area.py`, `For.py`, `For_2.py`, `While.py`, `Pass.py`) o tienen erratas menores (`diccionary.py`, `diccionary_v2.py`, `funtion.py`, `tuble.py`).
- **Sin pruebas automatizadas:** al ser ejercicios iniciales de consola, no incluyen suite de tests ni CI.
