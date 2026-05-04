import tkinter as tk
from tkinter import messagebox, ttk
from tkcalendar import DateEntry
from Models.users import User
from utils import validar_nif_nie

# Nota: Instalar librería (pip install tkcalendar) para el tema de fechas

class AddUserView:

    def __init__(self, root, user_service):
        
        self.root = root
        self.user_service = user_service

        self.window = tk.Toplevel(root, background='SkyBlue1',border=2) # Crea una nueva ventana que depende de root (ventana principal (tk.Tk()))
        self.window.title('Añadir Usuario')
        self.window.geometry('300x400')

        self.create_widgets()
    
    def create_widgets(self):
        
        tk.Label(self.window, text="NIF").grid(row=0, column=0, padx=10, pady=10)
        self.nif_entry = tk.Entry(self.window)
        self.nif_entry.grid(row=0, column=1)

        tk.Label(self.window, text="Nombre").grid(row=1, column=0, padx=10, pady=10)
        self.name_entry = tk.Entry(self.window)
        self.name_entry.grid(row=1, column=1)

        tk.Label(self.window, text="Fecha Nacimiento").grid(row=2, column=0, padx=10, pady=10)
        self.fecha_entry = DateEntry(self.window, width=12, background='darkblue', 
                      foreground='white', borderwidth=2, 
                      year=2000, date_pattern='yyyy/mm/dd') 
        self.fecha_entry.grid(row=2, column=1, padx=10, pady=5, sticky="w")

        tk.Label(self.window, text="Dirección").grid(row=3, column=0, padx=10, pady=10)
        self.address_entry = tk.Entry(self.window)
        self.address_entry.grid(row=3, column=1)

        tk.Label(self.window, text="Email").grid(row=4, column=0, padx=10, pady=10)
        self.email_entry = tk.Entry(self.window)
        self.email_entry.grid(row=4, column=1)

        tk.Label(self.window, text="Teléfono").grid(row=5, column=0, padx=10, pady=10)
        self.phone_entry = tk.Entry(self.window)
        self.phone_entry.grid(row=5, column=1)

        tk.Label(self.window, text="Rol").grid(row=6, column=0, padx=10, pady=10)
        self.rol_entry = ttk.Combobox(self.window, values=['Usuario', 'Bibliotecario'], state='readonly')
        self.rol_entry.current(0) # Valor por defecto usuario
        self.rol_entry.grid(row=6, column=1)

        tk.Button(
            self.window,
            text="💾 Guardar Usuario",
            bg="#3498db", 
            fg="white", 
            font=("Helvetica", 12, "bold"), 
            bd=0, cursor="hand2",
            activebackground="#2980b9", 
            activeforeground="white",
            command=self.save_user
        ).grid(row=7, column=0, columnspan=2, pady=20)
    
    def save_user(self):

        try:
            nif = validar_nif_nie(self.nif_entry.get())
            if nif:
                user = User(
                    name= self.name_entry.get(),
                    nif= self.nif_entry.get(),
                    date_birth= self.fecha_entry.get(),
                    address= self.address_entry.get(),
                    email= self.email_entry.get(),
                    phone= self.phone_entry.get(),
                    rol= self.rol_entry.get()
                )
            
                success, message = self.user_service.add_user(user)
            else:
                messagebox.showerror("Error", 'El NIF/NIE introducido no es correcto')
                raise ValueError('Revisar datos NIF/NIE')
                

            if success:
                messagebox.showinfo("Correcto", message)
                self.window.destroy()

        except Exception as e:
            messagebox.showerror("Error", str(e))
           