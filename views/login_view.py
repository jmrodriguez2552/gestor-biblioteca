import tkinter as tk
from tkinter import ttk, messagebox

class LoginStandard:
    def __init__(self, root, user_service, article_service, loan_service):
        self.root = root
        self.user_service = user_service
        self.article_service = article_service
        self.loan_service = loan_service

        self.root.title("Acceso Biblioteca")
        self.root.geometry("350x450")
        self.root.configure(bg="#2c3e50") # Fondo azul oscuro profesional

        # Estilo para los widgets (combobox y botones)
        style = ttk.Style()
        style.theme_use('clam')
        
        # Frame contenedor (blanco para resaltar)
        self.main_frame = tk.Frame(root, bg="#ffffff", bd=0)
        self.main_frame.place(relx=0.5, rely=0.5, anchor="center", width=300, height=380)

        # Título
        tk.Label(self.main_frame, text="BIENVENIDO", bg="#ffffff", fg="#2c3e50", 
                 font=("Helvetica", 18, "bold")).pack(pady=(30, 20))

        # Campo NIF
        tk.Label(self.main_frame, text="NIF / Usuario", bg="#ffffff", fg="#7f8c8d", 
                 font=("Helvetica", 10)).pack(anchor="w", padx=25)
        self.nif_entry = tk.Entry(self.main_frame, font=("Helvetica", 12), 
                                  bg="#ecf0f1", bd=0, highlightthickness=1, highlightbackground="#bdc3c7")
        self.nif_entry.pack(pady=(5, 15), padx=25, fill="x", ipady=5)

        # Campo Rol
        tk.Label(self.main_frame, text="Rol de Acceso", bg="#ffffff", fg="#7f8c8d", 
                 font=("Helvetica", 10)).pack(anchor="w", padx=25)
        self.rol_var = tk.StringVar(value="Usuario")
        self.rol_combo = ttk.Combobox(self.main_frame, textvariable=self.rol_var, 
                                      values=["Usuario", "Bibliotecario"], state="readonly", font=("Helvetica", 11))
        self.rol_combo.pack(pady=(5, 25), padx=25, fill="x")

        # Botón con efecto visual INGRESAR
        self.btn_login = tk.Button(self.main_frame, text="INGRESAR", bg="#3498db", fg="white", 
                                   font=("Helvetica", 12, "bold"), bd=0, cursor="hand2",
                                   activebackground="#2980b9", activeforeground="white",
                                   command=self.check_login
                                   )
        self.btn_login.pack(pady=20, padx=25, fill="x", ipady=8)

    def check_login(self):
        nif = self.nif_entry.get()
        rol = self.rol_var.get()

        try:

            if nif != '':  
                success, message = self.user_service.search_user_and_rol(nif, rol)
                if success:
                    messagebox.showinfo("Correcto", message)
                    if rol.lower() == 'bibliotecario':
                        messagebox.showinfo("Éxito", f"Accediendo panel administrador como {rol}\nNIF: {nif}")
                        self.open_admin_view()

                    elif rol.lower() == 'usuario':
                        messagebox.showinfo("Éxito", f"Accediendo a la biblioteca\nUsuario: {nif}")
                        self.open_user__view()
                else:
                    messagebox.showinfo("Error", message)

            else:
                messagebox.showwarning("Error", "Por favor, introduce tu NIF")
                       
        except Exception as e:
             messagebox.showerror("Error", str(e))
  
    def open_admin_view(self):
        
        from views.admin_view import AdminView
        AdminView(self.root, self.user_service, self.article_service, self.loan_service)
    
    def open_user__view(self):
        
        from views.user_view import UserView
        UserView(self.root, self.user_service, self.article_service, self.loan_service)
