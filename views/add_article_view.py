import tkinter as tk
from tkinter import messagebox, ttk
from Models.investigation import Investigation
from Models.magazines import Magazines
from Models.books import Book
from Models.cds import Cd
from Models.dvds import Dvd
from utils import ArticleType


class AddArticleView:
    
    def __init__(self, root, article_service):
        self.root = root
        self.article_service = article_service

        self.window = tk.Toplevel(root, background='SkyBlue1',border=2) 
        self.window.title('Añadir Artículo')
        self.window.geometry('300x300')

        self.create_widgets()
    
    def create_widgets(self):

        tk.Label(self.window, text='Tipo Articulo').grid(row=0, column=0, padx=10, pady=10)
        self.type_entry = ttk.Combobox(self.window, values=['book', 'cd', 'dvd', 'magazine', 'investigation'], state='readonly')
        self.type_entry.grid(row=0, column=1)

        tk.Label(self.window, text="Título").grid(row=1, column=0, padx=10, pady=10)
        self.title_entry = tk.Entry(self.window)
        self.title_entry.grid(row=1, column=1)

        tk.Label(self.window, text="Autor").grid(row=2, column=0, padx=10, pady=10)
        self.author_entry = tk.Entry(self.window)
        self.author_entry.grid(row=2, column=1)

        tk.Label(self.window, text="Genero").grid(row=3, column=0, padx=10, pady=10)
        self.genre_entry = tk.Entry(self.window)
        self.genre_entry.grid(row=3, column=1)

        tk.Label(self.window, text="Localización").grid(row=4, column=0, padx=10, pady=10)
        self.location_entry = tk.Entry(self.window)
        self.location_entry.grid(row=4, column=1)


        tk.Button(
            self.window,
            text="💾 Guardar Artículo",
            bg="#3498db", fg="white", 
            font=("Helvetica", 12, "bold"), 
            bd=0, cursor="hand2",
            activebackground="#2980b9", activeforeground="white",
            command=self.save_article
        ).grid(row=6, column=0, columnspan=2, pady=20)

    
    def save_article(self):

        try:

            type_article = ArticleType(self.type_entry.get())
            
            title = self.title_entry.get()
            author = self.author_entry.get()
            genre = self.genre_entry.get()
            location = self.location_entry.get()
            

            if type_article == ArticleType.BOOK: 

                article = Book(title=title, author=author, genre=genre, location=location)

            elif type_article == ArticleType.CD:

                article = Cd(title=title, author=author, genre=genre, location=location)

            elif type_article == ArticleType.DVD:

                article = Dvd(title=title, author=author, genre=genre, location=location)

            elif type_article == ArticleType.MAGAZINE:

                article = Magazines(title=title, author=author, genre=genre, location=location)

            elif type_article == ArticleType.INVESTIGATION:

                article = Investigation(title=title, author=author, genre=genre, location=location)
            else:
                raise Exception('Tipo de artículo no válido')
        
            success, message = self.article_service.add_article(article)
            if success:
                messagebox.showinfo("Éxito", message)
                self.window.destroy()

        except Exception as e:
            print(e)
            messagebox.showerror("Error", str(e))




