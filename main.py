import customtkinter as ctk
from tkinter import messagebox

# Oyna sozlamalari
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class GitHubCloneApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("GitHub Desktop Clone - Python")
        self.geometry("900x600")

        # Loyiha uchun grid (to'r) strukturasi
        self.grid_columnconfigure(0, weight=1) # Chap panel (Sidebar)
        self.grid_columnconfigure(1, weight=3) # O'ng panel (Main)
        self.grid_rowconfigure(0, weight=1)

        # --- SIDEBAR (Chap panel) ---
        self.sidebar = ctk.CTkFrame(self, width=250, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")

        # Profil qismi
        self.profile_lbl = ctk.CTkLabel(self.sidebar, text="👤 Nurbek", font=("Arial", 20, "bold"))
        self.profile_lbl.pack(pady=20, padx=10)

        self.repo_label = ctk.CTkLabel(self.sidebar, text="Repositories", font=("Arial", 16, "bold"))
        self.repo_label.pack(pady=(10, 5), padx=20, anchor="w")

        # Repozitoriyalar ro'yxati uchun Scrollable Frame
        self.repo_list_frame = ctk.CTkScrollableFrame(self.sidebar, label_text="")
        self.repo_list_frame.pack(pady=10, padx=10, fill="both", expand=True)

        # Boshlang'ich repozitoriyalar
        self.my_repos = ["universal-toolkit", "tasbeh-app", "python-learning"]
        self.refresh_repos()

        # Yangi repo yaratish tugmasi
        self.new_repo_btn = ctk.CTkButton(self.sidebar, text="+ New", fg_color="#2ea44f", 
                                           hover_color="#2c974b", command=self.add_new_repo)
        self.new_repo_btn.pack(pady=20, padx=20, fill="x")

        # --- MAIN CONTENT (O'ng panel) ---
        self.main_content = ctk.CTkFrame(self, fg_color="transparent")
        self.main_content.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

        self.welcome_lbl = ctk.CTkLabel(self.main_content, text="Dashboard", font=("Arial", 24, "bold"))
        self.welcome_lbl.pack(anchor="w", pady=(0, 20))

        # Yangiliklar tasmasi (Feed)
        self.feed_frame = ctk.CTkScrollableFrame(self.main_content, label_text="Recent activity")
        self.feed_frame.pack(fill="both", expand=True)

        self.add_feed_item("You created universal-toolkit 2 hours ago")
        self.add_feed_item("Python reached version 3.12")
        self.add_feed_item("CustomTkinter is trending in Python community")

    def refresh_repos(self):
        # Ro'yxatni tozalab qayta chizish
        for widget in self.repo_list_frame.winfo_children():
            widget.destroy()
        
        for repo in self.my_repos:
            btn = ctk.CTkButton(self.repo_list_frame, text=repo, fg_color="transparent", 
                                 text_color="gray", anchor="w", hover_color="#333333")
            btn.pack(fill="x", pady=2)

    def add_new_repo(self):
        # Dialog oynasi orqali nom olish
        dialog = ctk.CTkInputDialog(text="Repozitoriya nomini kiriting:", title="New Repo")
        repo_name = dialog.get_input()
        
        if repo_name:
            self.my_repos.append(repo_name)
            self.refresh_repos()
            self.add_feed_item(f"You created {repo_name} just now")
            messagebox.showinfo("Muvaffaqiyatli", f"{repo_name} repozitoriyasi yaratildi!")

    def add_feed_item(self, text):
        item = ctk.CTkLabel(self.feed_frame, text=f"• {text}", font=("Arial", 14), anchor="w")
        item.pack(fill="x", pady=5, padx=10)

if __name__ == "__main__":
    app = GitHubCloneApp()
    app.mainloop()