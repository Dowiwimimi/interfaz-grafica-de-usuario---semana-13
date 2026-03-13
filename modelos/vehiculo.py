#es la clase que representa un vehículo dentro del garaje

class Vehiculo:

    def __init__(self, placa, marca, propietario):
        #guarda la información del vehículo
        self.placa = placa
        self.marca = marca
        self.propietario = propietario

    def __str__(self):
        #es la representación en texto del vehículo
        return f"{self.placa} - {self.marca} - {self.propietario}"