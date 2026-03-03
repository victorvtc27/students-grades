

with open("numeros.txt", "a") as f:
    pal = input("Ingrese una palabra o frase: ")
    f.write(pal+ "\n")

with open("numeros.txt", "r") as f:
    for linea in f:
        print(linea.strip())    