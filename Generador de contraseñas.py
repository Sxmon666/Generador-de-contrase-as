import random
import string

def generar_contraseña(longitud=12, usar_simbolos=True):
    """
    Genera una contraseña segura.
    
    Parámetros:
    longitud (int): Cantidad de caracteres de la contraseña.
    usar_simbolos (bool): Indica si se incluyen símbolos.
    
    Retorna:
    str: Contraseña generada.
    """

    if longitud < 4:
        raise ValueError("La longitud debe ser al menos 4 caracteres.")

    
    letras = string.ascii_letters
    numeros = string.digits
    simbolos = string.punctuation if usar_simbolos else ""

    
    contraseña = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(numeros)
    ]

    if usar_simbolos:
        contraseña.append(random.choice(simbolos))

 
    todos_caracteres = letras + numeros + simbolos
    while len(contraseña) < longitud:
        contraseña.append(random.choice(todos_caracteres))

    # Mezclar para que no siga patrón fijo
    random.shuffle(contraseña)

    return "".join(contraseña)


# Programa principal
if __name__ == "__main__":
    try:
        cantidad = int(input("¿Cuántas contraseñas quieres generar? "))
        longitud = int(input("¿Qué longitud deben tener? "))
        simbolos = input("¿Incluir símbolos? (s/n): ").lower() == 's'

        print("\n Contraseñas generadas:\n")
        for i in range(cantidad):
            print(f"{i+1}. {generar_contraseña(longitud, simbolos)}")

    except ValueError as e:
        print("Error:", e)
