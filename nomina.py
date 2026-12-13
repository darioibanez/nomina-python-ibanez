#Funcion para validar que solo se ingrese texto
from datetime import datetime

def validar_texto(mensaje):
    while True:
            texto = (input(mensaje)).strip().title()             # Elimina espacios es blanco principio y al final, convierte el texto a Titulo
            if texto.replace(" ", "").isalpha():                 # comprobar que el contenido esté formado por letras isalpha()
                return texto
            else:
                print("El texto solo debe contener letras. Intente nuevamente.")

#Funcion para validar que se ingrese un numero decimal
def validar_decimal(mensaje, minimo):
    while True:
        try:
            valor = float(input(mensaje))
            if valor < minimo:
                print("El valor ingresado no es válido")
            else:
                return valor
        except ValueError:
            print("Ingrese un número decimal válido")

# Clase para realizar los cálculos contables del empleado
class Calculo:
    def __init__(self, sueldo, horas, bono, anticipo):
        self.sueldo = sueldo
        self.horas = horas
        self.bono = bono
        self.anticipo = anticipo

    # Calculo del valor de las horas extras
    def horas_extras(self):
        valor_total_hora = self.horas * (self.sueldo / 240) * 1.5
        return valor_total_hora

    # Calculo de ingresos totales
    def ingresos(self):
        total_ingresos = self.sueldo + self.bono + self.horas_extras()
        return total_ingresos

    # Calculo del aporte al IESS
    def aporte_iess(self):
        aporte_iess = self.ingresos() * 0.0945
        return aporte_iess

    # Calculo de descuentos totales
    def descuentos(self):
        total_descuentos = self.anticipo + self.aporte_iess()
        return total_descuentos

    # Calculo del valor a recibir
    def sueldo_neto(self):
            total_recibir = self.ingresos() - self.descuentos()
            return total_recibir

# ciclo while principal que se repite hasta que se ejecute todo el código
# al terminar el cáclulo pregunta al usuario si desea hacer otro
while True:
    # INGRESO DE DATOS TEXTO
    nombre = validar_texto("Ingrese el nombre del Empleado: ")
    cargo = validar_texto("Ingrese el cargo del Empleado: ")

    #ciclo while Validación de la cédula ecuatoriana
    while True:
        correcto = True
        cedula = input("Ingrese el número de cédula sin guion: ")
        if len(cedula) == 10 and cedula.isdigit():
            provincia = int(cedula[:2])
            #validacion de los digitos de provincia
            if (provincia >= 1 and provincia <= 24) or  provincia == 30:
                #validacion del tercer digito
                tercer_digito = int (cedula[2])
                if tercer_digito < 6 :
                    coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]        # lista de coeficientes para multiplicar
                    suma = 0
                    #validacion del digito verificador
                    for i in range(9):
                        resultado = int(cedula[i]) * coeficientes[i]  # multiplica cada dígito por su coeficiente.
                        if resultado > 9:
                            resultado = resultado - 9
                        suma = suma + resultado                       # Acumula los resultados
                    residuo = suma % 10                               # obtiene el residuo de dividir la suma para 10
                    if residuo == 0:
                        digito_verificador = 0
                    else:
                        digito_verificador = 10 - residuo
                    if digito_verificador == int(cedula[9]):        # se compara que el digito verificador sea igual al decimo digito de la cxedula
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

    # INGRESO DE DATOS NUMERICOS
    sueldo = validar_decimal("Ingrese el sueldo del Empleado: ", 0.01)
    bono = validar_decimal("Ingrese el valor del BONO del Empleado: ", 0)

    # #ciclo while Validación de la cantidad de horas extras
    while True:
        try:
            horas = int(input("Ingrese la cantidad de H.extras: "))
            if horas < 0 or horas > 60 :
                print("Las horas extras deben estar entre 0 y 60 ")
            else:
                break
        except ValueError:
         print("Las horas extras deben ser un número entero")

    # Crear el objeto empleado a partir de la clase Calculo
    empleado = Calculo(sueldo, horas, bono, 0)
    total_horas = empleado.horas_extras()                                                     # se llama al metodo horas_extras()
    total_ingresos = empleado.ingresos()                                                      # se llama al metodo ingresos()

    # Ciclo while: Validación que el anticipo no sea mayor a los ingresos
    while True:
        try:
            anticipo = float(input("Ingrese el valor del Anticipo del Empleado: "))
            if anticipo < 0:
                print("El anticipo no puede ser negativo")
            elif anticipo > total_ingresos:
                print(f"El anticipo no puede ser mayor que los ingresos ($ {total_ingresos:.2f})")
            else:
                break
        except ValueError:
            print("Ingrese un número decimal válido")

    empleado.anticipo = anticipo                                                             # Actualiza el atributo anticipo
    total_aporte_iess = empleado.aporte_iess()                                               # se llama al metodo aporte_iess()
    total_descuentos = empleado.descuentos()                                                 # se llama al metodo descuentos()
    sueldo_neto = empleado.sueldo_neto()                                                     # se llama al metodo sueldo_neto()

    # Obtener la fecha actual
    fecha = datetime.now().strftime("%d/%m/%Y")

    # Mostrar los datos personales del empleado por consola
    print("\n")
    print("=" * 40)
    print("             ROL DE PAGOS")
    print("=" * 40)
    print(f"Fecha de calculo: {fecha}")
    print("-" * 40)
    print(f"Los datos del empleado son: ")
    print(f"Nombres : {nombre}")
    print(f"Cedula : {cedula}")
    print(f"Cargo : {cargo}")

    #  Mostrar los resultados de los cálculos contables
    print("")
    print(f"Los datos contables son: ")
    print(f"       INGRESOS ")
    print(f"Sueldo: ${sueldo:.2f}")
    print(f"Bono de Desempeño: ${bono:.2f}")
    print(f"Horas Extras: ${total_horas:.2f}")
    print(f"Total Ingresos: ${total_ingresos:.2f}")

    print()
    print(f"       DESCUENTOS")
    print(f"Anticipos: ${anticipo:.2f}")
    print(f"Aporte al IESS: ${total_aporte_iess:.2f}")
    print(f"Total Descuentos: ${total_descuentos:.2f}")
    print(f"LIQUIDO A RECIBIR: ${sueldo_neto:.2f}")

    # # Clasificar el sueldo neto según el rango establecido
    # se imprime elvalor que el empleado debe recibir

    if sueldo_neto < 500:
        print("rango bajo de sueldo")
    elif  sueldo_neto <= 1000:
        print("rango medio de sueldo")
    else:
        print("rango alto de sueldo")

    # Consultar si se desea realizar un nuevo cálculo
    print("")
    while True:
        respuesta = input("Desea realizar un nuevo calculo? (s/n): ").lower().strip()
        if respuesta == "s":
            print("Iniciando un nuevo calculo...")
            break
        elif respuesta == "n":
            print("Calculo de nomina finalizado correctamente.")
            print("Gracias por utilizar el programa. Hasta pronto!")
            input("Presione Enter para salir...")
            break
        else:
            print("Respuesta incorrecta. Ingrese s o n.")
    if respuesta == "n":
        break    

    
    #print("")
    #respuesta = input("¿Desea realizar un nuevo calculo? (s/n): ").lower().strip()
    #if respuesta in ["s", "si", "sí"]:
     #   print("\nIniciando un nuevo calculo...\n")
   #print("==========================================")
#print("Cálculo de nómina finalizado correctamente.")
#print("==========================================")     
 #   else:
  #      print("Gracias por utilizar el programa. ¡Hasta pronto!")
   #     input("Presione Enter para salir...")
    #    break
