# 
nombre_completo = input("Ingrese su nombre completo: ")
programa_estudios=input ("ingrese el programa de estudios al cual pertenece:")

# 
promedio= float (input("Ingrese el promedio obtenido en su examen de admision (0 al 20):"))

# reglas de Negocio (Logica Selectiva)
if promedio >= 17:
    estado = "Beca de Exelencia"
    monto_a_pagar = 0.00
elif 13 <= 16.9:
    estado = "Admitido Regular"
    monto_a_pagar = 150.00
else:
    estado = "Lista de Espera"
    monto_a_pagar = 0.00 
#
print ("/n" +"=*40)
print ("ticket de ")

