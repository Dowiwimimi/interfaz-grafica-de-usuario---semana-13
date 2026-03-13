#Aquí va la lógica del programa, es decir elmanejo de vehículos

from modelos.vehiculo import Vehiculo


class GarajeServicio:

    def __init__(self):
        #la lista donde se almacenarán los vehículos
        self.vehiculos = []

    def agregar_vehiculo(self, placa, marca, propietario):
        #crea el objeto vehículo
        vehiculo = Vehiculo(placa, marca, propietario)

        #para guardarlo en la lista
        self.vehiculos.append(vehiculo)

        return vehiculo

    def obtener_vehiculos(self):
        #devuelve todos los vehículos registrados
        return self.vehiculos