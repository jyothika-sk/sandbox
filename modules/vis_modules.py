# modules/vis_module.py
import customtkinter as ctk

def render(parent):
    ctk.CTkLabel(master=parent, text="Visualization Module", font=ctk.CTkFont(size=18, weight="bold")).pack(pady=12)
    ctk.CTkLabel(master=parent, text="Network map, packet flow animations and charts will appear here.").pack(pady=8)
