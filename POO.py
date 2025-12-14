class ClimaSemanal:
    """Se presenta el clima semanal, con métodos para ingresar datos y calcular promedio.
    """
    def __init__(self):
        self._temperaturas = [] 

    def ingresar_datos(self):
        """ingresar las temperaturas diarias de la semana."""
        
        for dia in range(1, 8):
            temp = float(input(f"Ingrese la temperatura para el día {dia}: "))
            self._temperaturas.append(temp)

    def calcular_promedio(self):
        """calcular el promedio semanal de temperaturas.
        Retorna el promedio o 0 si no hay datos.
        """
        if len(self._temperaturas) == 0:
            return 0.0
        return sum(self._temperaturas) / len(self._temperaturas)

# Uso de la clase
if __name__ == "__main__":
    semana = ClimaSemanal()
    semana.ingresar_datos()
    promedio = semana.calcular_promedio()
    print(f"El promedio semanal de temperatura es: {promedio:.2f}°C")
