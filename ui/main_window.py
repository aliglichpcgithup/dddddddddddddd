import customtkinter as ctk
from tkinter import messagebox
import os
import threading
import sys
from PIL import Image
from core.launcher import AGCore

class AGLauncherUI(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("AG Launcher")
        self.geometry("400x550")
        self.resizable(False, False)
        self.launcher = AGCore()
        self.create_widgets()

    def get_resource(self, rel):
        if hasattr(sys, '_MEIPASS'):
            return os.path.join(sys._MEIPASS, rel)
        return os.path.join(os.path.abspath("."), rel)

    def create_widgets(self):
        # Логотип
        try:
            img_path = self.get_resource("pixil-frame-0.png")
            logo_image = ctk.CTkImage(Image.open(img_path), size=(100, 100))
            ctk.CTkLabel(self, image=logo_image, text="").pack(pady=20)
        except:
            pass

        ctk.CTkLabel(self, text="AG LAUNCHER", font=("Courier New", 26, "bold"), text_color="#00ffcc").pack()

        self.nick_entry = ctk.CTkEntry(self, placeholder_text="Никнейм", width=250, height=40)
        self.nick_entry.insert(0, "Player")
        self.nick_entry.pack(pady=10)

        self.version_select = ctk.CTkComboBox(self, values=["1.21.1", "1.18.2", "1.16.5", "1.12.2"], width=250)
        self.version_select.set("1.21.1")
        self.version_select.pack(pady=10)

        self.start_btn = ctk.CTkButton(self, text="ИГРАТЬ", fg_color="#2e7d32", width=250, height=50, command=self.run)
        self.start_btn.pack(pady=20)

        ctk.CTkButton(self, text="📁 Моды", width=120, fg_color="#424242", command=self.open_mods).pack()

        self.status = ctk.CTkLabel(self, text="Готов", text_color="#888888")
        self.status.pack(side="bottom", pady=10)

    def open_mods(self):
        path = os.path.join(os.getcwd(), "AGLauncher_Data", "mods")
        os.makedirs(path, exist_ok=True)
        if sys.platform == "win32": os.startfile(path)
        else: subprocess.run(["xdg-open", path])

    def run(self):
        v = self.version_select.get()
        u = self.nick_entry.get()
        self.start_btn.configure(state="disabled")
        threading.Thread(target=self.launch_worker, args=(u, v), daemon=True).start()

    def launch_worker(self, u, v):
        try:
            self.launcher.install_game(v, lambda m: self.status.configure(text=m))
            self.launcher.launch(v, u)
            self.after(5000, lambda: self.start_btn.configure(state="normal"))
        except Exception as e:
            messagebox.showerror("Ошибка", str(e))
            self.start_btn.configure(state="normal")

if __name__ == "__main__":
    app = AGLauncherUI()
    app.mainloop()