while True:

    nombre =input("Ingrese Nombre del Empleado: ")
    cargo =input("Ingrese el Crago del Empleado: ")
    #cedula= int(input("Ingrese el numeo de cedula sin guiom: "))

    #ciclo while que se repite hasta que se valide el núnero de cedula
    while True:
        correcto = True
        cedula = input("Ingrese el número de cédula sin guion: ")
        if len(cedula) == 10 and cedula.isdigit():
            #print ("cedula valida")

            provincia = int(cedula[:2])
            if provincia >= 1 and provincia <= 24:
                print ("Código de provincia valido")

                tercer_digito = int (cedula[2])
                if tercer_digito <= 6 :
                    print ("Tercer digito valido")

                    cedula = cedula
                    coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
                    suma = 0

                    for i in range(9):
                        digito = int(cedula[i])
                        resultado = digito * coeficientes[i]

                        if resultado > 9:
                            resultado = resultado - 9
                        suma = suma + resultado

                    residuo = suma % 10
                    if residuo == 0:
                        digito_verificador = 0
                    else:
                        digito_verificador = 10 - residuo

                    if digito_verificador == int(cedula[9]):
                        print("Cédula válida")
                        break
                    else:
                        print("Cédula no válida")
                        correcto = False

                else:
                    print ("El tercer dígito no es válido")
                    correcto = False
            else:
                print ("El código de provincia no es válido")
                correcto = False

        else:
           print ("Ingrese una cédula de 10 dígitos numéricos")
           correcto = False

        if correcto:
            break
        else:
            print("Ingrese correctamente la cédula")

    #ciclo while que se repite hasta que se valide el dato correcto del sueldo
    while True:
        try:
            sueldo = float(input("Ingrese el sueldo base mensual (USD): "))
            if sueldo <= 0:
                print("El sueldo del empleado deber ser mayo que 0")
            else:
                break
        except ValueError:
         print("El sueldo del empleado debe ser un número decimal")

    while True:
        try:
            bono = float(input("Ingrese el valor del bono (USD): "))
            if bono < 0:
                print("El valor del bono no puede ser negativo")
            else:
                break
        except ValueError:
         print("El valor del bono debe ser un número decimal")

    while True:
        try:
            anticipo = float(input("Ingrese el valor del anticipo (USD): "))
            if anticipo < 0:
                print("El valor del anticipo no puede ser negativo")
            else:
                break
        except ValueError:
         print("El valor del anticipo debe ser un número decimal")

    #ciclo while que se repite hasta que se ingrese el numero correcto de horas extras
    while True:
        try:
            horas = int(input("Ingrese la cantiodad de H.extras: "))
            if horas <= 0 or horas > 60 :
                print("Las h.extras no deben ser mayor a 48 ")
            else:
                break
        except ValueError:
         print("Las h.extraso debe ser un número entero")


    #Calcuo
    class calculo:
        def __init__(self, sueldo, horas, bono, anticipo):
            self.sueldo = sueldo
            self.hora_extra = horas
            self.bono = bono
            self.anticipo = anticipo


        def Valor_hora(self):
            valor_hora = (self.sueldo / 240) * 1.5
            return valor_hora

        def Valor_hora_extra(self):
            Valor_hora_extra = self.hora * self.Valor_hora()
            return Valor_hora_extra

        def aporte_iess(self):
            aporte_iess = self.sueldo * 0.0945
            return aporte_iess

        def ingresos(self):
            ingresos = self.sueldo + self.bono
            return ingresos

        def descuentos(self):
            descuentos = self.anticipo + self.aporte_iess()
            return descuentos

        def total_pagar(self):
            if self.descuentos() > self.ingresos():
                print("Error: Los descuentos no pueden ser mayores que los ingresos")
                return None
            else:
                total_pagar = self.ingresos() - self.descuentos()
                return total_pagar

    empleado = calculo(sueldo,horas,bono, anticipo)
    resultado1 = empleado.Valor_hora()
    resultado2 = empleado.aporte_iess()
    resultado3 = empleado.descuentos()

    print(f"Valor de la hora: ${resultado1:.2f}")
    print(f"Aporte: ${resultado2:.2f}")
    print(f"desc: ${resultado3:.2f}")

    resultado4 = empleado.total_pagar()
    if resultado4 is None:
        print("No se puede calcular el pago.")
    else:
        print(f"TOTAL: ${resultado4:.2f}")

    respuesta = input("¿Desea realizar un nuevo calculo? (s/n): ").lower().strip()
    if respuesta in ["s", "si", "sí"]:
        print("\nIniciando un nuevo calculo...\n")
    else:
        print("Gracias por utilizar el programa. ¡Hasta pronto!")
        break