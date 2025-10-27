import tkinter as tk
from tkinter import ttk, messagebox

class ClientWindow:
    def __init__(self, parent, db):
        self.db = db
        self.win = tk.Toplevel(parent)
        self.win.title("Gestión de Clientes")
        self.win.geometry("850x450")
        self.win.minsize(750, 400)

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

        # === TOOLBAR ===
        toolbar = ttk.Frame(main)
        toolbar.pack(fill="x", pady=(0, 8))
        ttk.Button(toolbar, text="🔄 Refrescar lista", command=self.cargar).pack(side="right", padx=3)

        # === CONTENEDOR PRINCIPAL ===
        content = ttk.Frame(main)
        content.pack(fill="both", expand=True)

        content.columnconfigure(0, weight=3)
        content.columnconfigure(1, weight=1)
        content.rowconfigure(0, weight=1)

        # === Tabla de clientes ===
        tree_frame = ttk.Frame(content)
        tree_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        cols = ("id", "nombre", "telefono", "direccion", "correo")
        self.tree = ttk.Treeview(tree_frame, columns=cols, show="headings", height=15)
        for col, h in zip(cols, ["ID", "Nombre", "Teléfono", "Dirección", "Correo"]):
            self.tree.heading(col, text=h)
            self.tree.column(col, anchor="center", width=130)
        self.tree.pack(fill="both", expand=True)

        # Scrollbar
        scroll = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scroll.set)
        scroll.pack(side="right", fill="y")

        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        # === Panel de formulario ===
        form_frame = ttk.LabelFrame(content, text="Datos del cliente", padding=10)
        form_frame.grid(row=0, column=1, sticky="nsew")
        form_frame.columnconfigure(1, weight=1)

        labels = ["Nombre", "Teléfono", "Dirección", "Correo"]
        self.entries = {}

        for i, lab in enumerate(labels):
            ttk.Label(form_frame, text=lab + ":").grid(row=i, column=0, sticky="w", pady=3)
            ent = ttk.Entry(form_frame)
            ent.grid(row=i, column=1, sticky="ew", pady=3)
            self.entries[lab.lower()] = ent

        # === Botones CRUD dentro del formulario ===
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=len(labels), column=0, columnspan=2, pady=(10, 0))

        ttk.Button(btn_frame, text="➕ Agregar", command=self.agregar).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="✏️ Editar", command=self.editar).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="🗑️ Eliminar", command=self.eliminar).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="🧹 Limpiar", command=self.limpiar_campos).pack(side="left", padx=5)

    # ======== FUNCIONES CRUD ========
    def cargar(self):
        for r in self.tree.get_children():
            self.tree.delete(r)
        for row in self.db.listar_clientes():
            self.tree.insert("", "end", values=row)

    def on_select(self, event):
        sel = self.tree.selection()
        if sel:
            id_, nombre, tel, dir_, mail = self.tree.item(sel[0])['values']
            self.entries['nombre'].delete(0, 'end'); self.entries['nombre'].insert(0, nombre)
            self.entries['teléfono'].delete(0, 'end'); self.entries['teléfono'].insert(0, tel)
            self.entries['dirección'].delete(0, 'end'); self.entries['dirección'].insert(0, dir_)
            self.entries['correo'].delete(0, 'end'); self.entries['correo'].insert(0, mail)

    def limpiar_campos(self):
        for ent in self.entries.values():
            ent.delete(0, 'end')
        self.tree.selection_remove(self.tree.selection())

    def agregar(self):
        nombre = self.entries['nombre'].get().strip()
        if not nombre:
            messagebox.showwarning("Nombre", "El nombre es obligatorio.")
            return
        self.db.agregar_cliente(
            nombre,
            self.entries['teléfono'].get(),
            self.entries['dirección'].get(),
            self.entries['correo'].get()
        )
        messagebox.showinfo("✅ Éxito", "Cliente agregado correctamente.")
        self.cargar()
        self.limpiar_campos()

    def editar(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Seleccione", "Seleccione un cliente para editar.")
            return
        id_ = self.tree.item(sel[0])['values'][0]
        self.db.actualizar_cliente(
            id_,
            self.entries['nombre'].get(),
            self.entries['teléfono'].get(),
            self.entries['dirección'].get(),
            self.entries['correo'].get()
        )
        messagebox.showinfo("✅ Éxito", "Cliente actualizado correctamente.")
        self.cargar()
        self.limpiar_campos()

    def eliminar(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Seleccione", "Seleccione un cliente para eliminar.")
            return
        id_ = self.tree.item(sel[0])['values'][0]
        if messagebox.askyesno("Confirmar", "¿Seguro que desea eliminar este cliente?"):
            self.db.eliminar_cliente(id_)
            messagebox.showinfo("🗑️ Eliminado", "Cliente eliminado correctamente.")
            self.cargar()
            self.limpiar_campos()
