import customtkinter as ctk
import tkinter as tk
from tkinter import ttk

from pages_setget import build_setget
from pages_hahd_quick import build_hahd_quick


ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Generate Command ADAS & DMS")
        self.geometry("1200x780")
        try:
            self.state("zoomed")
        except Exception:
            pass

        header = ctk.CTkFrame(self, height=80)
        header.pack(fill="x", padx=12, pady=(12, 6))
        ctk.CTkLabel(header, text="Generate Command ADAS & DMS", font=ctk.CTkFont(size=20, weight="bold")).pack(anchor="w", padx=0, pady=(8, 0))
        ctk.CTkLabel(header, text="Thai UI • Algorithm/Sensitivity/Voice enabled • GET(255) • HA/HD/HC sliders", font=ctk.CTkFont(size=12)).pack(anchor="w", padx=0)

        self.content = ctk.CTkFrame(self)
        self.content.pack(fill="both", expand=True, padx=12, pady=12)

        self.notebook = ttk.Notebook(self.content)
        self.notebook.pack(fill="both", expand=True)

        self.pages = {}
        build_setget(self)
        build_hahd_quick(self)

        try:
            style = ttk.Style()
            style.layout('TNotebook.Tab', [])
        except Exception:
            pass

        nav_values = ["คำสั่ง (SET/GET)", "HA/HD/HC (Threshold)", "คำสั่งหลัก (Quick)"]
        self.nav = ctk.CTkSegmentedButton(self.content, values=nav_values, font=ctk.CTkFont(size=16, weight="bold"))
        def _on_nav(value):
            v = (value or "").strip()
            if "SET/GET" in v:
                self.show_page("set")
            elif ("HA/HD/HC" in v) or ("Threshold" in v):
                self.show_page("threshold")
            else:
                self.show_page("quick")
        self.nav.configure(command=_on_nav)
        self.nav.pack(pady=(6, 4), before=self.notebook)
        self.nav.set("HA/HD/HC (Threshold)")
        _on_nav("HA/HD/HC (Threshold)")

        try:
            self.notebook.select(0)
        except Exception:
            pass

    def show_page(self, name: str):
        if name in self.pages:
            try:
                self.notebook.select(self.pages[name])
            except Exception:
                idx = list(self.pages.keys()).index(name)
                self.notebook.select(idx)


if __name__ == "__main__":
    app = App()
    app.mainloop()
