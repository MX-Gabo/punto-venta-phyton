import tkinter as tk
from tkinter import ttk, messagebox
from tienda1.gui.product_window import ProductWindow
from tienda1.gui.client_window import ClientWindow
from tienda1.gui.sales_window import SalesWindow

class MainWindow:
    def __init__(self, root, db, usuario, rol):
        self.root = root
        self.db = db
        self.usuario = usuario
        self.rol = rol
        self.root.title("Tienda - Principal")
        self.root.geometry("900x520")
        self.root.configure(bg="#e8f5e9")



        # ----- Paleta -----
        verde_principal = "#43a047"
        verde_claro = "#66bb6a"
        verde_oscuro = "#2e7d32"
        azul_refrescar = "#0097A7"
        azul_hover = "#26C6DA"
        texto = "#1b5e20"

        # ----- Estilos -----
        style = ttk.Style()
        style.theme_use("clam")

        # Estilos generales
        style.configure("TLabel", background="#e8f5e9", foreground=texto, font=("Poppins", 11))
        style.configure("TButton",
                        background=verde_principal,
                        foreground="white",
                        font=("Poppins", 10, "bold"),
                        padding=6)
        style.map("TButton",
                  background=[("active", verde_claro)],
                  relief=[("pressed", "sunken")])

        # Estilo específico para el botón Refrescar
        style.configure("Refrescar.TButton",
                        background=azul_refrescar,
                        foreground="black",  # color del texto negro
                        font=("Poppins", 10, "bold"),
                        padding=6)
        style.map("Refrescar.TButton",
                  background=[("active", azul_hover)],
                  relief=[("pressed", "sunken")])

        # Estilo para tabla
        style.configure("Treeview",
                        background="white",
                        fieldbackground="white",
                        font=("Poppins", 10),
                        foreground="#1b5e20")
        style.configure("Treeview.Heading",
                        background=verde_principal,
                        foreground="white",
                        font=("Poppins", 10, "bold"))
        style.map("Treeview.Heading",
                  background=[("active", verde_claro)])

        # ----- CABECERA -----
        header = ttk.Frame(root, padding=10, style="TFrame")
        header.pack(fill='x')

        ttk.Label(header, text=f"👤 Usuario: {usuario}    │    🔰 Rol: {rol}",
                  font=("Poppins", 11, "bold"), foreground=verde_oscuro).pack(side='left')

        # Menú de navegación
        nav_frame = ttk.Frame(header)
        nav_frame.pack(side='right')

        ttk.Button(nav_frame, text="📦 Productos", command=self.open_productos).pack(side='left', padx=5)
        ttk.Button(nav_frame, text="👥 Clientes", command=self.open_clientes).pack(side='left', padx=5)
        ttk.Button(nav_frame, text="💰 Ventas", command=self.open_ventas).pack(side='left', padx=5)
        ttk.Button(nav_frame, text="🚪 Salir", command=root.quit).pack(side='left', padx=5)

        # ----- CUERPO PRINCIPAL -----
        frame_table = ttk.Frame(root, padding=10)
        frame_table.pack(fill='both', expand=True)

        ttk.Label(frame_table, text="📋 Lista de productos disponibles",
                  font=("Poppins", 13, "bold"), foreground=verde_principal).pack(anchor="w", pady=(0, 5))

        # Treeview con encabezados
        columns = ("id", "nombre", "tipo", "cantidad", "color", "talla", "precio")
        self.tree = ttk.Treeview(frame_table, columns=columns, show='headings', height=15)
        for col, h in [("id", "ID"), ("nombre", "Nombre"), ("tipo", "Tipo"),
                       ("cantidad", "Cantidad"), ("color", "Color"),
                       ("talla", "Talla"), ("precio", "Precio")]:
            self.tree.heading(col, text=h)
            self.tree.column(col, anchor='center', width=100)
        self.tree.pack(expand=True, fill='both', pady=5)

        # Scrollbar vertical
        scroll_y = ttk.Scrollbar(frame_table, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scroll_y.set)
        scroll_y.pack(side="right", fill="y")

        # ----- BOTÓN REFRESCAR CON COLOR DISTINTO -----
        ttk.Button(root, text="🔄 Refrescar lista", style="Refrescar.TButton", command=self.cargar_productos).pack(pady=10)

        # Cargar productos inicial
        self.cargar_productos()

    # ----- FUNCIONES -----
    def cargar_productos(self):
        for r in self.tree.get_children():
            self.tree.delete(r)
        for row in self.db.listar_productos():
            self.tree.insert("", "end", values=row)

    def open_productos(self):
        ProductWindow(self.root, self.db, on_close=self.cargar_productos)

    def open_clientes(self):
        ClientWindow(self.root, self.db)

    def open_ventas(self):
        SalesWindow(self.root, self.db, usuario=self.usuario)
