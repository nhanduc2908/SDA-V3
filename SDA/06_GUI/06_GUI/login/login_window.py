import tkinter as tk
from tkinter import ttk, messagebox
from .auth_handler import AuthHandler

class LoginWindow:
    def __init__(self, root, callback):
        self.root = root
        self.callback = callback
        self.auth = AuthHandler()
        self.setup_ui()
    
    def setup_ui(self):
        self.frame = ttk.Frame(self.root)
        self.frame.pack(expand=True, fill=tk.BOTH)
        
        title = ttk.Label(self.frame, text="LOGIN SYSTEM", font=('Arial', 24, 'bold'))
        title.pack(pady=30)
        
        form_frame = ttk.Frame(self.frame)
        form_frame.pack(pady=20)
        
        ttk.Label(form_frame, text="Username:", font=('Arial', 12)).grid(row=0, column=0, pady=5, padx=10, sticky='e')
        self.username_entry = ttk.Entry(form_frame, font=('Arial', 12), width=25)
        self.username_entry.grid(row=0, column=1, pady=5, padx=10)
        self.username_entry.focus()
        
        ttk.Label(form_frame, text="Password:", font=('Arial', 12)).grid(row=1, column=0, pady=5, padx=10, sticky='e')
        self.password_entry = ttk.Entry(form_frame, font=('Arial', 12), width=25, show="*")
        self.password_entry.grid(row=1, column=1, pady=5, padx=10)
        
        self.username_entry.bind('<Return>', lambda e: self.password_entry.focus())
        self.password_entry.bind('<Return>', lambda e: self.login())
        
        button_frame = ttk.Frame(form_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=20)
        
        login_btn = ttk.Button(button_frame, text="Login", command=self.login, width=15)
        login_btn.pack(side=tk.LEFT, padx=5)
        
        clear_btn = ttk.Button(button_frame, text="Clear", command=self.clear_fields, width=15)
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        demo_frame = ttk.Frame(self.frame)
        demo_frame.pack(pady=20)
        ttk.Label(demo_frame, text="Demo: admin/admin123", font=('Arial', 10), foreground='gray').pack()
    
    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        
        if not username or not password:
            messagebox.showwarning("Warning", "Please enter username and password!")
            return
        
        user_data = self.auth.authenticate(username, password)
        
        if user_data:
            messagebox.showinfo("Success", f"Welcome {user_data['full_name']}!")
            self.callback(user_data)
        else:
            messagebox.showerror("Error", "Invalid username or password!")
            self.password_entry.delete(0, tk.END)
            self.password_entry.focus()
    
    def clear_fields(self):
        self.username_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)
        self.username_entry.focus()
    
    def destroy(self):
        self.frame.destroy()
