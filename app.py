
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from database import DB_NAME

class CRMApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("CRM Tkinter")
        self.geometry("800x400")

        tabs = ttk.Notebook(self)
        tabs.pack(fill="both", expand=True)

        self.clients_tab = ttk.Frame(tabs)
        tabs.add(self.clients_tab, text="Clients")

        self.build_clients()

    def build_clients(self):
        frame = self.clients_tab

        form = ttk.Frame(frame)
        form.pack(pady=10)

        self.nom = ttk.Entry(form)
        self.prenom = ttk.Entry(form)
        self.email = ttk.Entry(form)
        self.tel = ttk.Entry(form)

        for i, (label, widget) in enumerate([
            ("Nom", self.nom),
            ("Prénom", self.prenom),
            ("Email", self.email),
            ("Téléphone", self.tel)
        ]):
            ttk.Label(form, text=label).grid(row=0, column=i*2)
            widget.grid(row=0, column=i*2+1)

        ttk.Button(form, text="Ajouter", command=self.add_client).grid(row=0, column=8, padx=5)

        self.tree = ttk.Treeview(frame, columns=("Nom","Prénom","Email","Téléphone"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.pack(fill="both", expand=True)

        self.load_clients()

    def add_client(self):
        if not self.nom.get() or not self.prenom.get():
            messagebox.showerror("Erreur", "Nom et prénom requis")
            return

        conn = sqlite3.connect(DB_NAME)
        c = conn.cursor()
        c.execute("INSERT INTO clients VALUES (NULL,?,?,?,?)",
                  (self.nom.get(), self.prenom.get(), self.email.get(), self.tel.get()))
        conn.commit()
        conn.close()

        for e in (self.nom, self.prenom, self.email, self.tel):
            e.delete(0, "end")

        self.load_clients()

    def load_clients(self):
        for i in self.tree.get_children():
            self.tree.delete(i)

        conn = sqlite3.connect(DB_NAME)
        c = conn.cursor()
        for row in c.execute("SELECT nom, prenom, email, telephone FROM clients"):
            self.tree.insert("", "end", values=row)
        conn.close()
