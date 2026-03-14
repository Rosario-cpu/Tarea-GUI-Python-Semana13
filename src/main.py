import tkinter as tk
from tkinter import messagebox


# =========================================================
# CLASE PRINCIPAL DE LA INTERFAZ GRÁFICA (POO)
# Esta clase encapsula todos los componentes y la lógica de la app
# =========================================================

class MiAplicacionGUI:
    def __init__(self, root):
        """
        Método Constructor: Se ejecuta al crear el objeto de la clase.
        Inicializa la ventana principal y los widgets de Tkinter.
        """
        self.root = root
        self.root.title("Gestor de Tareas Universitarias - Semana 13")
        self.root.geometry("420x520")  # Dimensiones de la ventana (Ancho x Alto)
        self.root.config(bg="#f8f9fa")  # Color de fondo (Estilo Bootstrap light)

        # --- SECCIÓN DE DISEÑO (CONSTRUCCIÓN DE LA INTERFAZ) ---

        # Etiqueta de Título: Uso de fuentes personalizadas
        self.label_titulo = tk.Label(root, text="Panel de Gestión de Actividades",
                                     font=("Segoe UI", 14, "bold"), bg="#f8f9fa", fg="#333")
        self.label_titulo.pack(pady=20)

        # Instrucción para el usuario
        self.label_instruccion = tk.Label(root, text="Escriba una nueva tarea o dato:",
                                          font=("Arial", 10), bg="#f8f9fa")
        self.label_instruccion.pack()

        # Campo de entrada (Entry): Permite la captura de datos por teclado
        self.entrada_texto = tk.Entry(root, width=35, font=("Arial", 11), borderwidth=2)
        self.entrada_texto.pack(pady=10)

        # Contenedor (Frame): Para organizar los botones de forma horizontal
        self.frame_botones = tk.Frame(root, bg="#f8f9fa")
        self.frame_botones.pack(pady=15)

        # Botón Agregar: Implementa el manejo de eventos mediante el parámetro 'command'
        self.boton_agregar = tk.Button(self.frame_botones, text="Agregar Dato",
                                       command=self.agregar_dato,
                                       bg="#28a745", fg="white", font=("Arial", 9, "bold"),
                                       width=15, pady=5, cursor="hand2")
        self.boton_agregar.pack(side=tk.LEFT, padx=10)

        # Botón Limpiar: Resetea los componentes visuales
        self.boton_limpiar = tk.Button(self.frame_botones, text="Limpiar Lista",
                                       command=self.limpiar_lista,
                                       bg="#dc3545", fg="white", font=("Arial", 9, "bold"),
                                       width=15, pady=5, cursor="hand2")
        self.boton_limpiar.pack(side=tk.LEFT, padx=10)

        # Listbox: Widget para la visualización de datos en formato de lista
        self.label_lista = tk.Label(root, text="Registro de Actividades:",
                                    font=("Arial", 10, "italic"), bg="#f8f9fa")
        self.label_lista.pack(pady=5)

        self.lista_datos = tk.Listbox(root, width=50, height=10, font=("Consolas", 10),
                                      borderwidth=2, relief="groove")
        self.lista_datos.pack(pady=5, padx=20)

        # Mensaje de cortesía (Final de la interfaz)
        self.label_gracias = tk.Label(root, text="¡Gracias por usar nuestro software académico!",
                                      font=("Arial", 9, "bold"), fg="#6c757d", bg="#f8f9fa")
        self.label_gracias.pack(pady=20)

    # --- SECCIÓN DE LÓGICA Y MANEJO DE EVENTOS ---

    def agregar_dato(self):
        """
        Función que recupera el string del Entry y lo inserta en el Listbox.
        Incluye validación para evitar entradas vacías.
        """
        dato = self.entrada_texto.get()  # Captura el texto ingresado
        if dato.strip():  # Valida que no sean solo espacios en blanco
            self.lista_datos.insert(tk.END, f"→ {dato}")  # Inserta al final de la lista
            self.entrada_texto.delete(0, tk.END)  # Limpia el campo de entrada
        else:
            # Lanza una ventana de diálogo (Alerta) si el campo está vacío
            messagebox.showwarning("Entrada Requerida", "Por favor, ingrese un texto válido.")

    def limpiar_lista(self):
        """
        Borra todos los elementos del Listbox y limpia el Entry.
        """
        self.lista_datos.delete(0, tk.END)
        self.entrada_texto.delete(0, tk.END)


# --- BLOQUE DE INICIALIZACIÓN ---
if __name__ == "__main__":
    # Crea la instancia raíz de la aplicación (la ventana base)
    root_ventana = tk.Tk()

    # Crea el objeto de la clase MiAplicacionGUI y le pasa la ventana raíz
    mi_app = MiAplicacionGUI(root_ventana)

    # Inicia el bucle de espera de eventos (necesario para que la GUI funcione)
    root_ventana.mainloop()
