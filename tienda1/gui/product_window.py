import tkinter as tk
from tkinter import ttk, messagebox

class ProductWindow:
    def __init__(self, parent, db, on_close=None):
        self.db = db
        self.on_close = on_close
        self.win = tk.Toplevel(parent)
        self.win.title("Gestión de Productos")
        self.win.geometry("950x500")
        self.win.minsize(850, 450)

        self._set_style()
        self._create_widgets()
        self.cargar()
        # 🔹 Ajustar al contenido automáticamente
        self.win.update()  # Calcula el tamaño real después de crear los widgets
        self.win.geometry("")  # Le dice a Tkinter que se ajuste al contenido

    # ======== ESTILO GENERAL ========
    def _set_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
        style.configure("TButton", font=("Segoe UI", 10))
        style.configure("TLabel", font=("Segoe UI", 10))
        style.configure("TEntry", padding=4)
        style.configure("TLabelframe", font=("Segoe UI", 10, "bold"))

    # ======== INTERFAZ ========
    def _create_widgets(self):
        main = ttk.Frame(self.win, padding=10)
        main.pack(fill="both", expand=True)

        # === TOOLBAR SUPERIOR (solo refrescar) ===
        toolbar = ttk.Frame(main)
        toolbar.pack(fill="x", pady=(0, 8))
        ttk.Button(toolbar, text="🔄 Refrescar lista", command=self.cargar).pack(side="right", padx=3)

        # === CONTENEDOR PRINCIPAL ===
        content = ttk.Frame(main)
        content.pack(fill="both", expand=True)

        # Distribución adaptativa
        content.columnconfigure(0, weight=3)
        content.columnconfigure(1, weight=1)
        content.rowconfigure(0, weight=1)

        # === Tabla de productos ===
        tree_frame = ttk.Frame(content)
        tree_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        cols = ("id", "nombre", "tipo", "cantidad", "color", "talla", "precio")
        self.tree = ttk.Treeview(tree_frame, columns=cols, show="headings", height=15)
        for col, h in zip(cols, ["ID", "Nombre", "Tipo", "Cantidad", "Color", "Talla", "Precio"]):
            self.tree.heading(col, text=h)
            self.tree.column(col, anchor="center", width=100)
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        # Scrollbar
        scroll = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scroll.set)
        scroll.pack(side="right", fill="y")

        # === Panel de formulario (derecha) ===
        form_frame = ttk.LabelFrame(content, text="Detalles del producto", padding=10)
        form_frame.grid(row=0, column=1, sticky="nsew")

        labels = ["Nombre", "Tipo", "Cantidad", "Color", "Talla", "Precio"]
        self.entries = {}

        for i, lab in enumerate(labels):
            ttk.Label(form_frame, text=lab + ":").grid(row=i, column=0, sticky="w", pady=3)
            ent = ttk.Entry(form_frame)
            ent.grid(row=i, column=1, sticky="ew", pady=3)
            self.entries[lab.lower()] = ent

        form_frame.columnconfigure(1, weight=1)

        # === Botones CRUD dentro del formulario ===
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=len(labels), column=0, columnspan=2, pady=(10, 0))

        ttk.Button(btn_frame, text="➕ Agregar", command=self.agregar).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="✏️ Editar", command=self.editar).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="🗑️ Eliminar", command=self.eliminar).pack(side="left", padx=5)

    # ======== FUNCIONES CRUD ========
    def cargar(self):
        for r in self.tree.get_children():
            self.tree.delete(r)
        for row in self.db.listar_productos():
            self.tree.insert("", "end", values=row)

    def on_select(self, event):
        sel = self.tree.selection()
        if sel:
            vals = self.tree.item(sel[0])['values']
            _, nombre, tipo, cantidad, color, talla, precio = vals
            for key, val in zip(["nombre","tipo","cantidad","color","talla","precio"],
                                [nombre, tipo, cantidad, color, talla, precio]):
                self.entries[key].delete(0, 'end')
                self.entries[key].insert(0, val)

    def agregar(self):
        try:
            nombre = self.entries['nombre'].get().strip()
            tipo = self.entries['tipo'].get().strip()
            cantidad = int(self.entries['cantidad'].get() or 0)
            color = self.entries['color'].get().strip()
            talla = self.entries['talla'].get().strip()
            precio = float(self.entries['precio'].get() or 0.0)
            if not nombre:
                raise ValueError("El nombre es obligatorio.")
        except Exception as e:
            messagebox.showerror("Error", f"Datos inválidos: {e}")
            return
        self.db.agregar_producto(nombre, tipo, cantidad, color, talla, precio)
        self.cargar()
        if self.on_close: self.on_close()
        messagebox.showinfo("✅ Éxito", "Producto agregado correctamente.")

    def editar(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Seleccione", "Seleccione un producto para editar.")
            return
        id_ = self.tree.item(sel[0])['values'][0]
        try:
            nombre = self.entries['nombre'].get().strip()
            tipo = self.entries['tipo'].get().strip()
            cantidad = int(self.entries['cantidad'].get() or 0)
            color = self.entries['color'].get().strip()
            talla = self.entries['talla'].get().strip()
            precio = float(self.entries['precio'].get() or 0.0)
        except Exception as e:
            messagebox.showerror("Error", f"Datos inválidos: {e}")
            return
        self.db.actualizar_producto(id_, nombre, tipo, cantidad, color, talla, precio)
        self.cargar()
        if self.on_close: self.on_close()
        messagebox.showinfo("✅ Éxito", "Producto actualizado correctamente.")

    def eliminar(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Seleccione", "Seleccione un producto para eliminar.")
            return
        id_ = self.tree.item(sel[0])['values'][0]
        if messagebox.askyesno("Confirmar", "¿Seguro que desea eliminar este producto?"):
            self.db.eliminar_producto(id_)
            self.cargar()
            if self.on_close: self.on_close()
            messagebox.showinfo("🗑️ Eliminado", "Producto eliminado correctamente.")
