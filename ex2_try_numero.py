# Validando de numeros possitivos

numero = None

while numero is None:
    try:
        numero = int(input("Digite um numero positivo: "))
        if numero <= 0:
            print("Erro! Voce deve digitar um numero positivo. Tente novamente.")
            numero = None
    except ValueError:
        print("Erro! Voce deve digitar um numero inteiro. Tente novamente.")
print(f"Numero digitado: {numero}")