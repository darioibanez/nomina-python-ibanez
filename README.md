# Sistema de Nómina en Python

**Autor:** Dario Francisco Ibañez Velastegui

**Asignatura:** Programación I – Universidad Ecotec

**Carrera:** Ingeniería en Redes Inteligentes y Ciberseguridad

## Descripción

Programa de consola en Python que calcula los ingresos totales, descuentos totales y el sueldo neto a recibir del empleado. Para el cálculo el usuario debe ingresar los datos personales y datos contables. El programa verifica que la cédula ecuatoriana sea válida, al igual que los datos ingresados sean del tipo correcto.

### Funcionalidades

- Ingreso de datos: nombre, cédula, cargo, sueldo base, bono, horas extra y anticipos.
- Validación de cédula ecuatoriana (longitud, código de provincia, tercer dígito y dígito verificador).
- Cálculo de horas extra con recargo del 50 %, total de ingresos, aporte personal al IESS (9,45 %), descuentos y sueldo neto.
- Validaciones con condicionales y `try/except`: el programa no se cierra si se ingresan datos incorrectos.
- Opción para calcular el rol de varios empleados sin reiniciar el programa.

## Ejecución

Requiere Python 3

**macOS / Linux:**
```bash
python3 nomina.py
```

**Windows:**
```bash
py nomina.py
```

### Ejecutable

El programa también puede generarse como ejecutable con PyInstaller:

```bash
py -m pip install pyinstaller
pyinstaller --onefile --name NOMBRE_DEL_EJECUTABLE nomina.py
```
## Mejoras propias

- Primera versión del programa (ingreso de datos, validación de la cédula, cálculos). ([196028f](https://github.com/darioibanez/nomina-python-ibanez/commit/196028f))
- Se agregaron funciones para validar texto y números y se muestra el rango de acuerdo al sueldo neto. ([13a7542](https://github.com/darioibanez/nomina-python-ibanez/commit/13a7542))
- Se corrigieron los rangos de horas extras y se agregó el título del rol de pagos. ([2957f72](https://github.com/darioibanez/nomina-python-ibanez/commit/2957f72))
- Se corrigió la validación de la cédula, el cálculo del IESS y la validación del anticipo. ([1ba46cc](https://github.com/darioibanez/nomina-python-ibanez/commit/1ba46cc))
- Se agregó el detalle de ingresos y descuentos en el recibo. ([3d5d2d3](https://github.com/darioibanez/nomina-python-ibanez/commit/3d5d2d3))
- Se agregó una pausa al final para que no se cierre la ventana del ejecutable. ([d53fa6c](https://github.com/darioibanez/nomina-python-ibanez/commit/d53fa6c))

## Mejoras de los compañeros

| Colaborador | Usuario GitHub | Mejora aportada | Commit |
|---|---|---|---|
| Richard Cango | [@richardcango15-cloud](https://github.com/richardcango15-cloud) | Agregó la fecha de cálculo al rol de pagos usando el módulo `datetime`. | [ba1a325](https://github.com/darioibanez/nomina-python-ibanez/commit/ba1a325) |
| Richard Campoverde | [@ricampoverde-cmd](https://github.com/ricampoverde-cmd) | Agregó un mensaje de confirmación al finalizar el cálculo. | [1a86926](https://github.com/darioibanez/nomina-python-ibanez/commit/1a86926) |

**Nota:** El aporte del compañero Richard Campoverde tenía un error de indentación que impedía ejecutar el programa. El aporte del compañero Richard cango funciona correctamente.

## Capturas

![Recibo generado](capturas/recibo.png)