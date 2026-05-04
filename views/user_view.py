import tkinter as tk
from tkinter import messagebox, ttk
from views.loan_from_user_view import LoanFromUserView

class UserView:
    
    def __init__(self, root, user_service, article_service, loan_service):
        
        self.root = root
        self.user_service = user_service
        self.article_service = article_service
        self.loan_service = loan_service

        self.window = tk.Toplevel(root, background='#2c3e50',border=2)
        self.window.title('Consultar Catálogo por tipo')
        self.window.geometry('600x400')

        self.create_widgets()
    
    def create_widgets(self):
        
        tk.Label(self.window, text="Tipo de artículo").pack(pady=10)
        self.type_combo = ttk.Combobox(
            self.window,
            values=['book', 'cd', 'dvd', 'magazine', 'investigation'],
            state="readonly"
        )
        self.type_combo.pack()


        tk.Button(
            self.window,
            text="🔍 Buscar",
            bg="#3498db", fg="white", 
            font=("Helvetica", 12, "bold"), 
            bd=0, cursor="hand2",
            activebackground="#2980b9", activeforeground="white",
            command=self.search_articles
        ).pack(pady=10)

        tk.Button(
            self.window,
            text="📝 Prestar artículo seleccionado",
            command=self.open_loan_window
        ).pack(pady=10)

        columns = ("id", "title", "genre", "location", "status")

        self.tree = ttk.Treeview(self.window, 
                                 columns=columns, 
                                 show="headings")
        
        # Estilos del Treeview
        style = ttk.Style()
        style.configure("Treeview", rowheight=25)

        # Cabezera tabla
        self.tree.heading("id", text="ID")
        self.tree.heading("title", text="Título")
        self.tree.heading("genre", text="Género")
        self.tree.heading("location", text="Ubicación")
        self.tree.heading("status", text="Estado")

        # Tamaño columnas
        self.tree.column("id", width=20, anchor="center")
        self.tree.column("title", width=150)
        self.tree.column("genre", width=100)
        self.tree.column("location", width=100)
        self.tree.column("status", width=100, anchor="center")

        # Scroll por si la tabla se hace muy grande
        scrollbar = ttk.Scrollbar(self.window, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        self.tree.pack(pady=10, fill="both", expand=True)


    def search_articles(self):

        try:

            type_selected = self.type_combo.get()

            print(type_selected)
            if not type_selected:
                raise Exception('Debes de seleccionar un tipo de artículo')
            
            from utils import ArticleType
            article_type = ArticleType(type_selected)
            
            articles = self.article_service.get_articles_by_type(article_type)
            
            # Limpiar tabla
            for row in self.tree.get_children():
                self.tree.delete(row)

            if not articles:
                messagebox.showinfo("Info", "No hay artículos disponibles")
                return
            
            for article in articles:

                status = "Disponible" if article.loanable == 1 else "No prestable/No disponible"

                self.tree.insert("", "end", values=(
                    article.id,
                    article.title,
                    article.genre,
                    article.location,
                    status
                ))
                
        except Exception as e:
            messagebox.showerror("Error", str(e))
    

    def get_selected_article(self):

        selected = self.tree.selection()

        if not selected:
            return None

        values = self.tree.item(selected[0])["values"]

        article_id = values[0]

        return article_id
    

    def open_loan_window(self):

        article_id = self.get_selected_article() 

        if article_id is None:

            messagebox.showwarning(
                "Aviso",
                "Seleccione un artículo de la tabla"
            )
            return

        LoanFromUserView(
            self.window,
            self.loan_service,
            article_id,
            on_success=self.search_articles
        )
     
