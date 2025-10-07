import random
import string

# Función para pedir al usuario que ingrese al menos un carácter
def pedir_caracteres(tipo, ejemplo):
    while True:
        valor = input(f"Introduce {tipo} que quieres incluir (ej: {ejemplo}): ").strip()
        if len(valor) > 0:
            return valor
        else:
            print(f" Error: debes ingresar al menos un {tipo}.")

# Solicitar datos al usuario
lower = pedir_caracteres("letras minúsculas", "abcdefghij")
upper = pedir_caracteres("letras mayúsculas", "KLMNOPQRST")
num = pedir_caracteres("números", "0123456789")
symbols = pedir_caracteres("símbolos", "$%*@")

# Validar longitud de la contraseña
while True:
    try:
        longitud = int(input("¿De cuántos caracteres quieres la contraseña? (entre 5 y 15): "))
        if 5 <= longitud <= 15:
            break
        else:
            print("⚠️ Error: la contraseña debe tener entre 5 y 15 caracteres.")
    except ValueError:
        print("⚠️ Ingresa un número válido.")

# Función para crear la contraseña
def crear_password(longitud):
    caracteres = lower + upper + num + symbols
    password = ""

    # Garantizar que tenga al menos un carácter de cada tipo
    password += random.choice(lower)
    password += random.choice(upper)
    password += random.choice(num)
    password += random.choice(symbols)

    # Completar con caracteres aleatorios hasta alcanzar la longitud deseada
    while len(password) < longitud:
        password += random.choice(caracteres)

    # Mezclar el orden final
    password = ''.join(random.sample(password, len(password)))
    return password

# Crear y mostrar la contraseña
nuevo_pass = crear_password(longitud)
print("\n✅ Tu nueva contraseña segura es:", nuevo_pass)
