with open("notas.txt","r") as f:
    for linea in f:
        linea = linea.strip() #esto quita los saltos de linea
        nombre, nota = linea.split(",")
        nota=float(nota)
        if nota> 4.0:
            print(f"El alumno {nombre} aprobo el curso con nota {nota}")