#es la nterfaz gráfica del sistema usando Tkinter

import tkinter as tk
from tkinter import ttk
from servicios.garaje_servicio import GarajeServicio


class AppGaraje:

    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de gestión de garaje :)")

        #crea el servicio
        self.servicio = GarajeServicio()

        #TITULO
        titulo = tk.Label(root, text="Registro de Vehículos", font=("Times New Roman", 16))
        titulo.pack(pady=10)

        #EL FRAME PARA LOS CAMPOS DE ENTRADA
        frame_form = tk.Frame(root)
        frame_form.pack(pady=10)

        #campo placa
        tk.Label(frame_form, text="Placa:").grid(row=0, column=0)
        self.entry_placa = tk.Entry(frame_form)
        self.entry_placa.grid(row=0, column=1)

        #campo marca
        tk.Label(frame_form, text="Marca:").grid(row=1, column=0)
        self.entry_marca = tk.Entry(frame_form)
        self.entry_marca.grid(row=1, column=1)

        # ES EL CAMPO PROPIETARIO
        tk.Label(frame_form, text="Propietario:").grid(row=2, column=0)
        self.entry_propietario = tk.Entry(frame_form)
        self.entry_propietario.grid(row=2, column=1)

        #BOTONES 
        frame_botones = tk.Frame(root)
        frame_botones.pack(pady=10)

        btn_agregar = tk.Button(frame_botones, text="Agregar Vehículo", command=self.agregar_vehiculo)
        btn_agregar.grid(row=0, column=0, padx=5)

        btn_limpiar = tk.Button(frame_botones, text="Limpiar", command=self.limpiar_campos)
        btn_limpiar.grid(row=0, column=1, padx=5)

        #ES LA TABLA PARA MOSTRAR LOS VEHÍCULOS REGISTRADOS
        self.tabla = ttk.Treeview(root, columns=("placa", "marca", "propietario"), show="headings")

        self.tabla.heading("placa", text="Placa")
        self.tabla.heading("marca", text="Marca")
        self.tabla.heading("propietario", text="Propietario")

        self.tabla.pack(pady=10)

    #es la función para agregar un vehículo
    def agregar_vehiculo(self):

        placa = self.entry_placa.get()
        marca = self.entry_marca.get()
        propietario = self.entry_propietario.get()

        if placa and marca and propietario:
            vehiculo = self.servicio.agregar_vehiculo(placa, marca, propietario)

            #mostrar en la tabla
            self.tabla.insert("", "end", values=(vehiculo.placa, vehiculo.marca, vehiculo.propietario))

            #limpia campos
            self.limpiar_campos()

    #es la función para limpiar los campos
    def limpiar_campos(self):
        self.entry_placa.delete(0, tk.END)
        self.entry_marca.delete(0, tk.END)
        self.entry_propietario.delete(0, tk.END)