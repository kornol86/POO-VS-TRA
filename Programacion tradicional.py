def ingresar_temperaturas():
    """Función para ingresar las temperaturas diarias, da una lista con 7 temperaturas."""
    temperaturas = []
    for dia in range(1, 8):
        temp = float(input(f"Ingrese la temperatura para el día {dia}: "))
        temperaturas.append(temp)
    return temperaturas

def calcular_promedio(temperaturas):
    """Función para calcular el promedio de las temperaturas.
    Recibe una lista de temperaturas y retorna el promedio."""
    if len(temperaturas) == 0:
        return 0.0
    return sum(temperaturas) / len(temperaturas)

# Programa principal
if __name__ == "__main__":
    temps = ingresar_temperaturas()
    promedio = calcular_promedio(temps)
    print(f"El promedio semanal de temperatura es: {promedio:.2f}°C")
