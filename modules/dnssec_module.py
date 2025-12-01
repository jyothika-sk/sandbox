# modules/dnssec_module.py
import customtkinter as ctk

def render(parent):
    ctk.CTkLabel(master=parent, text="DNSSEC Protection Module", font=ctk.CTkFont(size=18, weight="bold")).pack(pady=12)
    ctk.CTkLabel(master=parent, text="Toggle DNSSEC simulation to see how spoofing is prevented.").pack(pady=6)
    ctk.CTkButton(master=parent, text="Enable DNSSEC (placeholder)").pack(pady=8)
