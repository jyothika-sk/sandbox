# main.py
import threading
import os
import sys
import time
import customtkinter as ctk
from modules import auth_module, attack_sim, dnssec_module, vis_modules, logs_module, ai_detection

# Ensure logs folder exists
os.makedirs("logs", exist_ok=True)

APP_NAME = "Adaptive Spoofing Sandbox"

ctk.set_appearance_mode("Dark")   # Light / Dark
ctk.set_default_color_theme("dark-blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title(APP_NAME)
        self.geometry("980x650")
        self.protocol("WM_DELETE_WINDOW", self.on_close)

        # Top frame: title
        self.header = ctk.CTkFrame(master=self, height=80)
        self.header.pack(fill="x", padx=12, pady=(12, 6))
        self.title_label = ctk.CTkLabel(master=self.header, text=APP_NAME, font=ctk.CTkFont(size=22, weight="bold"))
        self.title_label.pack(anchor="w", padx=18, pady=12)

        # Left frame: module buttons (like menu)
        self.menu_frame = ctk.CTkFrame(master=self, width=220)
        self.menu_frame.pack(side="left", fill="y", padx=(12,6), pady=6)

        # Right frame: main content
        self.content = ctk.CTkFrame(master=self)
        self.content.pack(side="right", fill="both", expand=True, padx=(6,12), pady=6)

        # Buttons for modules
        self._add_menu_buttons()

        # Default panel
        self.current_panel = None
        self.show_welcome_panel()

    def _add_menu_buttons(self):
        pad = {'padx':12, 'pady':8}
        ctk.CTkLabel(master=self.menu_frame, text="Modules", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=(8,6))

        btn_specs = [
            ("Authentication", self.open_auth),
            ("Attack Simulation", self.open_attack_sim),
            ("AI Detection", self.open_ai_detection),
            ("Visualization", self.open_visualization),
            ("DNSSEC Protection", self.open_dnssec),
            ("Logs & Reports", self.open_logs),
            ("Settings", self.open_settings),
            ("Exit", self.on_close),
        ]
        for (text, cmd) in btn_specs:
            b = ctk.CTkButton(master=self.menu_frame, text=text, command=cmd, width=180)
            b.pack(**pad)

    def clear_content(self):
        for w in self.content.winfo_children():
            w.destroy()

    def show_welcome_panel(self):
        self.clear_content()
        lbl = ctk.CTkLabel(master=self.content, text="Welcome to Adaptive Spoofing Sandbox", font=ctk.CTkFont(size=20))
        lbl.pack(pady=24)
        info = (
            "Use the left menu to select a module.\n\n"
            "This is a safe simulation environment. No real attacks will be performed.\n\n"
            "Next: Implement Authentication Module (we'll do that now)."
        )
        ctk.CTkLabel(master=self.content, text=info, wraplength=560, justify="left").pack(padx=12)

    # Menu callbacks
    def open_auth(self):
        self.clear_content()
        auth_module.render(self.content)

    def open_attack_sim(self):
        self.clear_content()
        attack_sim.render(self.content)

    def open_ai_detection(self):
        self.clear_content()
        ai_detection.render(self.content)

    def open_visualization(self):
        self.clear_content()
        vis_modules.render(self.content)

    def open_dnssec(self):
        self.clear_content()
        dnssec_module.render(self.content)

    def open_logs(self):
        self.clear_content()
        logs_module.render(self.content)

    def open_settings(self):
        self.clear_content()
        ctk.CTkLabel(master=self.content, text="Settings (placeholder)").pack(pady=20)
        ctk.CTkLabel(master=self.content, text="Simulation speed, themes, sandbox options will be here.").pack()

    def on_close(self):
        # Perform any cleanup here
        self.destroy()
        sys.exit(0)


if __name__ == "__main__":
    app = App()
    app.mainloop()
