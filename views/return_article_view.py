import tkinter as tk
from tkinter import messagebox, ttk

class ReturnArticle:
    def __init__(self, root, user_service, article_service):

        self.root = root
        self.user_service = user_service
        self.article_service = article_service

        self.window = tk.Toplevel(root, background='SkyBlue1',border=2) # Crea una nueva ventana que depende de root (ventana principal (tk.Tk()))
        self.window.title('Devolución de artículo')
        self.window.geometry('300x300')

        self.create_widgets()
    
    def create_widgets(self):
            tk.Label(self.window, text="NIF Usuario").grid(row=0, column=0, padx=10, pady=10)
            self.nif_entry = tk.Entry(self.window)
            self.nif_entry.grid(row=0, column=1)

            tk.Label(self.window, text="Título Artículo Préstamo").grid(row=1, column=0, padx=10, pady=10)
            self.title_entry = tk.Entry(self.window)
            self.title_entry.grid(row=1, column=1)

            tk.Button(
                self.window,
                text="🔄 Devolver artículo",
                bg="#3498db", 
                fg="white", 
                font=("Helvetica", 12, "bold"), 
                bd=0, cursor="hand2",
                activebackground="#2980b9", 
                activeforeground="white",
                command=self.return_article_loan
            ).grid(row=2, column=0, columnspan=2, pady=20)
    

    def return_article_loan(self):
         
        nif = self.nif_entry.get()
        title = self.title_entry.get()

        try:

            success, message = self.article_service.return_article(nif, title)

            if success:
                messagebox.showinfo("Correcto", message)
                self.window.destroy()

        except Exception as e:
            messagebox.showerror("Error", str(e))
            print(e)