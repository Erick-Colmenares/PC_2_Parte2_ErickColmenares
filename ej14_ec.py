#Sistema de Examen Final
#EACV
nombre = "Erick Colmenares"
promedio = 78
matricula = True
activo = True

#Datos del Instituto
#EACV
estudiante = nombre
registro = nombre
alumnos = ["Erick Colmenares", "Alejandro Emanuel", "Pablo Barillas"]

#Validaciones
#EACV
promedio_valido = promedio >= 75
estado_valido = matricula and activo
mismo_registro = estudiante is registro
autorizado = nombre in alumnos

#Resultados
#EACV
print("Promedio Valido: ", promedio_valido)
print("Estado de Cuenta y Activo: ", estado_valido)
print("¿Es el mismo Registro Oficial?", mismo_registro)
print("¿?Esta en la Lista de Autorizados", autorizado)

#Validacion Final
#EACV
examen_final = promedio_valido and estado_valido and mismo_registro and autorizado
print("¿Puede presentarse en el Examen Final?", examen_final)