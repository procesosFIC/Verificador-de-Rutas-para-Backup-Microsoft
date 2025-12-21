import tkinter as tk

from models.verificador_model import PathCheckerModel
from views.main_view import MainView
from controller.verificador_controller import CheckerController

def main():
    """Función principal - punto de entrada de la aplicación"""
    root = tk.Tk()
    
    # Crear instancias MVC
    model = PathCheckerModel()
    view = MainView(root)
    controller = CheckerController(model, view)
    
    # Iniciar aplicación
    root.mainloop()


if __name__ == "__main__":
    main()