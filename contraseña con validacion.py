import random

# Función para pedir al usuario caracteres válidos según un conjunto permitido
def pedir_caracteres(tipo, ejemplo, lista_permitida):
    """
    Pide al usuario caracteres y valida que estén en la lista permitida.
    """
    while True:
        valor = input(f"Introduce {tipo} que quieres incluir (ej: {ejemplo}): ").strip()
        
        if len(valor) == 0:
            print(f"⚠️ Error: debes ingresar al menos un {tipo}.")
            continue
        
        # Validar que cada caracter esté en la lista permitida
        invalido = [c for c in valor if c not in lista_permitida]
        if invalido:
            print(f"⚠️ Error: los siguientes caracteres no están permitidos: {''.join(invalido)}")
        else:
            return valor

# --- Definir conjuntos permitidos ---
lower_permitido = "abcdefghij"
upper_permitido = "KLMNOPQRST"
num_permitido   = "0123456789"
symbols_permitido = "$%*@"

# --- Solicitar datos al usuario ---
lower = pedir_caracteres("letras minúsculas", lower_permitido, lower_permitido)
upper = pedir_caracteres("letras mayúsculas", upper_permitido, upper_permitido)
num   = pedir_caracteres("números", num_permitido, num_permitido)
symbols = pedir_caracteres("símbolos", symbols_permitido, symbols_permitido)

# --- Validar longitud de la contraseña ---
while True:
    try:
        longitud = int(input("¿De cuántos caracteres quieres la contraseña? (entre 5 y 15): "))
        if 5 <= longitud <= 15:
            break
        else:
            print("⚠️ Error: la contraseña debe tener entre 5 y 15 caracteres.")
    except ValueError:
        print("⚠️ Ingresa un número válido.")

# --- Función para crear la contraseña ---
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

# --- Crear y mostrar la contraseña ---
nuevo_pass = crear_password(longitud)
print("\n✅ Tu nueva contraseña segura es:", nuevo_pass)
