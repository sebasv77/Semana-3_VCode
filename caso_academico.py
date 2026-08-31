#funcion sin rettorno y sin parametros
def titulo():
    print("="*40)
    print("Universidad Privada del Norte")
    print("="*40)

#funcion con retorno con un parametro(mensaje)
def validar_nota(mensaje):
    while True:
        try:
            nota=float(input(mensaje))
            if nota>=0 and nota<=20:
                return nota
            else:
                print("ERROR, fuera de rango[0-20]")
        except ValueError:
            print("ERROR, debe ingresar un valor numerico..!!")
            
#funcion con retorno(EF)
def Calcular_EF(proyecto_final,lab):
    nota_EF=proyecto_final*0.6+lab*0.4
    return nota_EF

#funcion con retorno(Cisco)
def bono_Cisco(nota_EF,tiene_cisco):
    if tiene_cisco=="s":
        nota_EF+=1
        if nota_EF>20:
            nota_EF=20
    return nota_EF

#funcion con retorno(promedio)
def promedio_final(t1,t2,t3,ep,ef):
    promedio=t1*0.1+t2*0.2+t3+0.1+ep*0.2+ef*0.5
    return promedio

#funcion con retorno(estado academico)
def estado_acad(promedio):
    if promedio >=12:
        estado="APROBADO"
    else:
        estado="DESAPROBADO"
    return estado

titulo()
alumno=input("Ingresar nombre del estudiante: ")
print("************Ingresar notas*************")
t1=validar_nota("Ingresar nota T1(10%): ")
t2=validar_nota("Ingresar nota T2(10%): ")
t3=validar_nota("Ingresar nota T3(105): ")
ep=validar_nota("Ingresar nota Examen Parcial(20%): ")
print("Ingresar notas para el examen Final (50%): ")
proyecto_final=validar_nota("Ingresar nota del Proyecto Final(60%_EF): ")
nota_lab=validar_nota("Ingresar nota del laboratorio(40%_Ef): ")
while True:
    curso_cisco=input("Tiene certificado de curso Cisco[s/n]: ").lower()
    if curso_cisco in ["s","n"]:
        break
    else:
        print("ERROR..Ingresar solo [s o n]...!!")

nota_EF=Calcular_EF(proyecto_final,nota_lab)
nota_EF_cisco=bono_Cisco(nota_EF,curso_cisco)
promedio_pond=promedio_final(t1,t2,t3,ep,nota_EF_cisco)
estado=estado_acad(promedio_pond)

print("*"*40)
print("REPORTE DE NOTAS")
if curso_cisco=="s":
    print("Felicitaciones por llevar el curso de cisco")
print("Nota Examen Final: ",nota_EF_cisco)
print("Promedio ponderado: ",promedio_pond)
print("Estado academico: ",estado)
print("*"*40)
