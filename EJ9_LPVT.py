#Leslie Pamela Velásquez Tzarax (29)
#Ejercicio Final de Operadores
#Sistema de validación de estudiante para examen 

#Datos del estudiante ingresado por el sistema
nombre_estudiante = "Leslie Velásquez" #Tipo de variable: String; se coloca el nombre del estudiante
promedio = 78 #Tipo de variable: int; es el promedio de dich estudiante
matricula_pagada = True #Tipo de variable: boolean; indica que el estudiante tiene la matrícula pagada
activo = True #Tipo de variable: boolean; indica que sigue activo en sus estudios

#Datos institucionales
estudiante_registrado = nombre_estudiante #Se dice que está registrado
registro_oficial = nombre_estudiante #Misma referencia; se dice que es igual a cómo está escrito el nombre en la base de datos
alumno_autorizado = ["Leslie Velásquez", "Karen Mejía", "Sara Tipáz"] #Esta es la lista de los alumnos autorizados

#Validaciones
#Se deben cumplir los siguientes requisitos:
promedio_valido = promedio >= 75 #Comparación; tiene 75 puntos o más en promedio.
estado_valido = matricula_pagada and activo #Lógicos; tiene pagada su matrícula y estar activo en el sistema.
mismo_registro = estudiante_registrado is registro_oficial #Identidad; verifica que su registro es el mismo que el de la base de datos.
autorizado = nombre_estudiante in alumno_autorizado #Pertenencia; verifica si su nombre está en la lista de alumnos autorizados.

#Resultados; se imprime los valores
print("Promedio válido: ", promedio_valido)
print("Estado de cuenta y activo: ", estado_valido)
print("¿Es el mismo registro oficial?", mismo_registro)
print("¿Está en la lista de autorizados?", autorizado)

#Validación final combinado
puede_presentar_examen = promedio_valido and estado_valido and mismo_registro and autorizado
print("¿Puede presentar el examen final?", puede_presentar_examen)