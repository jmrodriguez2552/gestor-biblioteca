import tkinter as tk
from tkinter import ttk, messagebox
from views.add_user_view import AddUserView
from views.add_article_view import AddArticleView
from views.add_loan_view import AddLoanView
from views.return_article_view import ReturnArticle


class AdminView:
  
    def __init__(self, root, user_service, article_service, loan_service):

        self.root = root
        self.user_service = user_service
        self.article_service = article_service
        self.loan_service = loan_service

        
        self.root.title("Panel Bibliotecario")
        self.root.geometry("650x550")
        self.root.configure(bg="#2c3e50")

        self.main_frame = tk.Frame(self.root, bg="#ffffff", bd=0)
        self.main_frame.place(relx=0.5, rely=0.5, anchor="center", width=500, height=380)

        style = ttk.Style()
        style.theme_use('vista')

        # --- TRUCO DE CENTRADO ---
        # Configuramos las columnas 0 y 1 para que tengan el mismo peso (weight=1)
        # Esto hace que el contenido se distribuya equitativamente desde el centro
        self.main_frame.columnconfigure(0, weight=1)
        self.main_frame.columnconfigure(1, weight=1)

        # Creamos un frame interno para que el icono y el texto esten juntos
        header_frame = tk.Frame(self.main_frame, bg="#ffffff")
        header_frame.grid(row=0, column=0, columnspan=2, pady=(40, 30))
        try:
            self.logo_img = tk.PhotoImage(file="assets/library.png")
            self.logo_label = tk.Label(header_frame, image=self.logo_img, bg="#ffffff")
            self.logo_label.pack(side="left", padx=10)

        except:
             # Si no encuentra la imagen pone un icono genérico
             tk.Label(header_frame, text="📚", font=("Helvetica", 40), bg="#ffffff").pack(side="left", padx=10)

        tk.Label(header_frame, text="BIENVENIDO", bg="#ffffff", fg="#2c3e50", 
                font=("Helvetica", 18, "bold")).pack(side="left")
        
        #Configuración botones
        btn_config = {
            "bg": "#3498db", 
            "fg": "white", 
            "font": ("Helvetica", 11, "bold"), 
            "bd": 0, 
            "cursor": "hand2",
            "activebackground": "#2980b9", 
            "activeforeground": "white",
            "width": 20
        }
        tk.Button(
            self.main_frame,
            text="👤 Añadir Usuario",
            command=self.open_add_user,
            **btn_config
        ).grid(row=1, column=0, padx=10, pady=10, ipady=10, sticky="e") # 'e' para alinear a la derecha de su celda

        tk.Button(
            self.main_frame,
            text="📖 Añadir Artículo",
            command=self.open_add_article,
            **btn_config
        ).grid(row=1, column=1, padx=10, pady=10, ipady=10, sticky="w") # 'w' para alinear a la izquierda de su celda

        tk.Button(
            self.main_frame,
            text="📝 Registrar Préstamo",
            command=self.open_add_loan,
            **btn_config
        ).grid(row=2, column=0, padx=10, pady=10, ipady=10, sticky="e")

        tk.Button(
            self.main_frame,
            text="🔄 Devolver Artículo",
            command=self.open_return_article,
            **btn_config
        ).grid(row=2, column=1, padx=10, pady=10, ipady=10, sticky="w")

        tk.Button(
            self.main_frame,
            text="🚪Exit",
            bg="#e74c3c", fg="white", 
            font=("Helvetica", 12, "bold"), 
            bd=0, cursor="hand2",
            width=15,
            activebackground="#c0392b", 
            activeforeground="white",
            command=self.exit_user
        ).grid(row=3, column=0, columnspan=2, padx=10, pady=(40, 10), ipady=5)

    
    def open_add_user(self):
        AddUserView(self.root, self.user_service)
    
    def open_add_article(self):
        AddArticleView(self.root, self.article_service)

    def open_add_loan(self):

        AddLoanView(self.root, self.user_service, self.loan_service)

    def open_return_article(self):

        ReturnArticle(self.root, self.user_service, self.article_service)
    
    def exit_user(self):
        if messagebox.askyesno("Salir", "¿Cerrar sesión?"):
            self.user_service.exit_user_app()
            self.root.quit()
        
