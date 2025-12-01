# modules/logs_module.py
import customtkinter as ctk
import os

def render(parent):
    ctk.CTkLabel(master=parent, text="Logs & Reports", font=ctk.CTkFont(size=18, weight="bold")).pack(pady=12)
    logs_path = "logs"
    files = os.listdir(logs_path) if os.path.exists(logs_path) else []
    if not files:
        ctk.CTkLabel(master=parent, text="No logs yet. Run a simulation to generate logs.").pack(pady=6)
    else:
        for fname in files:
            ctk.CTkLabel(master=parent, text=f"- {fname}").pack(anchor="w", padx=12)
