alumnos= []

with open("notas.txt", "r") as f:
    for linea in f:
        linea = linea.strip() #elimina saltos de linea
        nombre, nota = linea.split(",")
        nota= float(nota)

        alumno= {"Nombre": nombre, "nota": nota}
        alumnos.append(alumno)
print(alumnos)        

mayor= alumnos[0]    
for alumno in alumnos:
    if alumno["nota"]>mayor["nota"]:
        mayor=alumno

menor=alumnos[0]
for alumno in alumnos:
    if alumno["nota"]<menor["nota"]:
        menor=alumno
suma=0
for alumno in alumnos:
    suma += alumno["nota"]
promedio= suma/len(alumnos)





print("La nota mayor es:", mayor)   
print("La nota menor es: ", menor)
print("El promedio de notas es:" , promedio)