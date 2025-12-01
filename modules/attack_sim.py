# modules/attack_sim.py
import customtkinter as ctk

def render(parent):
    ctk.CTkLabel(master=parent, text="Attack Simulation Module", font=ctk.CTkFont(size=18, weight="bold")).pack(pady=12)
    info = "Choose an attack to simulate: ARP Poisoning, DNS Spoofing, MITM (safe simulation)."
    ctk.CTkLabel(master=parent, text=info, wraplength=500, justify="left").pack(pady=8)
    btn_frame = ctk.CTkFrame(master=parent)
    btn_frame.pack(pady=8)
    ctk.CTkButton(master=btn_frame, text="Simulate ARP (placeholder)").pack(padx=6, pady=6)
    ctk.CTkButton(master=btn_frame, text="Simulate DNS Spoof (placeholder)").pack(padx=6, pady=6)
    ctk.CTkButton(master=btn_frame, text="Simulate MITM (placeholder)").pack(padx=6, pady=6)
