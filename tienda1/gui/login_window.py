import tkinter as tk
from tkinter import ttk, messagebox, font
from tienda1.gui.main_window import MainWindow

class LoginWindow:
    def __init__(self, root, db):
        self.root = root
        self.db = db
        self.root.title("Iniciar Sesión - Tienda")
        self.root.geometry("400x300")
        self.root.configure(bg="#e8f5e9")  # Verde muy claro

        # Paleta base
        verde_principal = "#43a047"
        verde_claro = "#66bb6a"
        texto = "#1b5e20"
        fondo_entrada = "#ffffff"

        # Configurar estilo visual
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("TLabel", background="#e8f5e9", foreground=texto, font=("Poppins", 11))
        style.configure("TEntry", fieldbackground=fondo_entrada, font=("Poppins", 10))
        style.configure("TButton",
                        background=verde_principal,
                        foreground="white",
                        font=("Poppins", 10, "bold"),
                        padding=6)
        style.map("TButton",
                  background=[("active", verde_claro)],
                  relief=[("pressed", "sunken")])

        # Contenedor centrado
        frame = ttk.Frame(root, padding=25)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        # Icono grande arriba (usando Unicode de un candado)
        lbl_icon = ttk.Label(frame, text="🔒", font=("Segoe UI Emoji", 40))
        lbl_icon.pack(pady=(0, 5))

        # Título
        ttk.Label(frame, text="Inicio de Sesión",
                  font=("Poppins", 16, "bold"),
                  foreground=verde_principal).pack(pady=(0, 10))

        # Usuario
        user_frame = ttk.Frame(frame)
        user_frame.pack(fill="x", pady=5)
        ttk.Label(user_frame, text="👤", font=("Segoe UI Emoji", 14)).pack(side="left", padx=5)
        self.ent_user = ttk.Entry(user_frame, width=28)
        self.ent_user.pack(side="left", fill="x", expand=True)

        # Contraseña
        pass_frame = ttk.Frame(frame)
        pass_frame.pack(fill="x", pady=5)
        ttk.Label(pass_frame, text="🔑", font=("Segoe UI Emoji", 14)).pack(side="left", padx=5)
        self.ent_pass = ttk.Entry(pass_frame, show="*", width=28)
        self.ent_pass.pack(side="left", fill="x", expand=True)

        # Botón
        ttk.Button(frame, text="Iniciar Sesión ✅", command=self.login).pack(pady=20)

        # Pie de página
        ttk.Label(frame, text="© 2025 Tienda Verde", font=("Poppins", 8), foreground="#388e3c").pack(pady=(5, 0))

    def login(self):
        u = self.ent_user.get().strip()
        p = self.ent_pass.get().strip()
        if not u or not p:
            messagebox.showwarning("Validación", "Ingrese usuario y contraseña")
            return

        res = self.db.verificar_usuario(u, p)
        if res:
            user_id, rol = res
            messagebox.showinfo("OK", f"Bienvenido {u} ({rol})")
            self.root.destroy()
            main = tk.Tk()
            MainWindow(main, self.db, usuario=u, rol=rol)
            main.mainloop()
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos")


# Ejemplo para probar la interfaz
if __name__ == "__main__":
    class FakeDB:
        def verificar_usuario(self, u, p):
            if u == "admin" and p == "1234":
                return (1, "Administrador")
            return None

    root = tk.Tk()
    app = LoginWindow(root, FakeDB())
    root.mainloop()
