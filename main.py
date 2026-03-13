#es el archivo principal que inicia la aplicación

import tkinter as tk
from ui.app_tkinter import AppGaraje


def main():
    #se crea una ventana principal
    root = tk.Tk()

    #se crea la aplicación
    app = AppGaraje(root)

    #se inicia la interfaz
    root.mainloop()


if __name__ == "__main__":
    main()