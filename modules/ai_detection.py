# modules/ai_detection.py
import customtkinter as ctk

def render(parent):
    ctk.CTkLabel(master=parent, text="AI Detection Module", font=ctk.CTkFont(size=18, weight="bold")).pack(pady=12)
    ctk.CTkLabel(master=parent, text="This module will load anomaly detection models and analyze packet features.").pack(pady=6)
    ctk.CTkButton(master=parent, text="Run Analysis (placeholder)").pack(pady=8)
