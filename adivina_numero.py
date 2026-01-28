import random

def jugar():
    numero_secreto = random.randint(1,100)
    intentos = 0
    adivinado = False

    print("Adivina el numero (entre el 1 y el 100) ")
    while not adivinado:
        intento = input("Ingresa un numero: ")
        if not intento.isdigit():
            print("Ingresa un numero valido")
            continue
        intento = int(intento)
        intentos += 1
        if intento < numero_secreto:
            print("Numero muy bajo")
        elif intento > numero_secreto:
            print("Numero muy alto")
        else:
            print(f"CORRECTO!! Lo lograste en {intentos} intentos")
            adivinado = True
def main():
    jugar()
if __name__ == "__main__":
        main()
