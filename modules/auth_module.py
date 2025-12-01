# modules/auth_module.py
"""
Authentication Module
- Register
- Login
- Logout
Stores users in SQLite (data/users.db)
Passwords are hashed using PBKDF2-HMAC (sha256).
Session (current username) stored in session.txt (simple approach for this tool).
"""

import os
import sqlite3
import hashlib
import binascii
import customtkinter as ctk

DB_DIR = "data"
DB_PATH = os.path.join(DB_DIR, "users.db")
SESSION_FILE = "session.txt"

# --- Helper functions: DB init, hashing, user CRUD ---
def ensure_db():
    os.makedirs(DB_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    email TEXT,
                    password_hash TEXT NOT NULL,
                    salt TEXT NOT NULL
                )""")
    conn.commit()
    conn.close()

def hash_password(password: str, salt: bytes = None):
    """
    Returns (salt_hex, hash_hex). If salt provided (bytes) it uses it, else generates a new one.
    Uses pbkdf2_hmac with sha256.
    """
    if salt is None:
        salt = os.urandom(16)
    hash_bytes = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)
    return binascii.hexlify(salt).decode(), binascii.hexlify(hash_bytes).decode()

def verify_password(stored_hash_hex: str, stored_salt_hex: str, provided_password: str):
    salt = binascii.unhexlify(stored_salt_hex.encode())
    _, computed_hash = hash_password(provided_password, salt)
    return computed_hash == stored_hash_hex

def create_user(username: str, email: str, password: str):
    ensure_db()
    salt_hex, hash_hex = hash_password(password)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO users (username, email, password_hash, salt) VALUES (?, ?, ?, ?)",
                    (username, email, hash_hex, salt_hex))
        conn.commit()
    except sqlite3.IntegrityError:
        conn.close()
        return False, "Username already exists."
    conn.close()
    return True, "User registered successfully."

def authenticate_user(username: str, password: str):
    ensure_db()
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT password_hash, salt FROM users WHERE username = ?", (username,))
    row = cur.fetchone()
    conn.close()
    if not row:
        return False, "User not found."
    stored_hash, stored_salt = row
    if verify_password(stored_hash, stored_salt, password):
        return True, "Authentication successful."
    else:
        return False, "Incorrect password."

def write_session(username: str):
    with open(SESSION_FILE, "w", encoding="utf-8") as f:
        f.write(username)

def clear_session():
    if os.path.exists(SESSION_FILE):
        os.remove(SESSION_FILE)

def get_current_user():
    if os.path.exists(SESSION_FILE):
        with open(SESSION_FILE, "r", encoding="utf-8") as f:
            return f.read().strip()
    return None

# --- GUI Rendering ---
def render(parent):
    """
    Renders the authentication UI on the provided parent frame.
    This function is called by main.py when the user clicks Authentication.
    """
    ensure_db()

    # Container frame
    container = ctk.CTkFrame(master=parent)
    container.pack(fill="both", expand=True, padx=12, pady=12)

    title = ctk.CTkLabel(master=container, text="Authentication", font=ctk.CTkFont(size=20, weight="bold"))
    title.pack(pady=(6, 12))

    # Tabs for Login / Register
    tabs = ctk.CTkTabview(master=container, width=560)
    tabs.pack(pady=6, padx=6, fill="x")
    tabs.add("Login")
    tabs.add("Register")

    # --- Login tab ---
    login_frame = tabs.tab("Login")
    ctk.CTkLabel(master=login_frame, text="Username").pack(anchor="w", padx=6, pady=(8,2))
    login_user = ctk.CTkEntry(master=login_frame, placeholder_text="Enter username")
    login_user.pack(fill="x", padx=6, pady=(0,6))

    ctk.CTkLabel(master=login_frame, text="Password").pack(anchor="w", padx=6, pady=(4,2))
    login_pass = ctk.CTkEntry(master=login_frame, placeholder_text="Enter password", show="*")
    login_pass.pack(fill="x", padx=6, pady=(0,8))

    login_message = ctk.CTkLabel(master=login_frame, text="", wraplength=520)
    login_message.pack(pady=(4,6))

    def on_login():
        user = login_user.get().strip()
        pwd = login_pass.get().strip()
        if not user or not pwd:
            login_message.configure(text="Please enter username and password.", text_color="orange")
            return
        ok, msg = authenticate_user(user, pwd)
        if ok:
            write_session(user)
            login_message.configure(text=f"✅ {msg} — Logged in as: {user}", text_color="green")
            # optionally update UI to show logout button
            show_logged_in_area(container)
        else:
            login_message.configure(text=f"❌ {msg}", text_color="red")

    ctk.CTkButton(master=login_frame, text="Login", command=on_login).pack(pady=(6,12))

    # --- Register tab ---
    reg_frame = tabs.tab("Register")
    ctk.CTkLabel(master=reg_frame, text="Username").pack(anchor="w", padx=6, pady=(8,2))
    reg_user = ctk.CTkEntry(master=reg_frame, placeholder_text="Choose a username")
    reg_user.pack(fill="x", padx=6, pady=(0,6))

    ctk.CTkLabel(master=reg_frame, text="Email (optional)").pack(anchor="w", padx=6, pady=(4,2))
    reg_email = ctk.CTkEntry(master=reg_frame, placeholder_text="Email")
    reg_email.pack(fill="x", padx=6, pady=(0,6))

    ctk.CTkLabel(master=reg_frame, text="Password").pack(anchor="w", padx=6, pady=(4,2))
    reg_pass = ctk.CTkEntry(master=reg_frame, placeholder_text="Choose password", show="*")
    reg_pass.pack(fill="x", padx=6, pady=(0,6))

    ctk.CTkLabel(master=reg_frame, text="Confirm Password").pack(anchor="w", padx=6, pady=(4,2))
    reg_pass2 = ctk.CTkEntry(master=reg_frame, placeholder_text="Confirm password", show="*")
    reg_pass2.pack(fill="x", padx=6, pady=(0,8))

    register_message = ctk.CTkLabel(master=reg_frame, text="", wraplength=520)
    register_message.pack(pady=(4,6))

    def on_register():
        u = reg_user.get().strip()
        e = reg_email.get().strip()
        p1 = reg_pass.get().strip()
        p2 = reg_pass2.get().strip()
        if not u or not p1 or not p2:
            register_message.configure(text="Please fill username and both password fields.", text_color="orange")
            return
        if p1 != p2:
            register_message.configure(text="Passwords do not match.", text_color="red")
            return
        ok, msg = create_user(u, e, p1)
        if ok:
            register_message.configure(text=f"✅ {msg} You can now login.", text_color="green")
            # clear fields
            reg_user.delete(0, 'end'); reg_email.delete(0, 'end'); reg_pass.delete(0, 'end'); reg_pass2.delete(0, 'end')
        else:
            register_message.configure(text=f"❌ {msg}", text_color="red")

    ctk.CTkButton(master=reg_frame, text="Register", command=on_register).pack(pady=(6,12))

    # --- Area to show currently logged-in user + logout ---
    def show_logged_in_area(parent_frame):
        # Remove any existing logged in frame
        existing = parent_frame.nametowidget(parent_frame.winfo_children()[-1]._name) if parent_frame.winfo_children() else None
        # build logged-in area
        current = get_current_user()
        # top separator
        sep = ctk.CTkFrame(master=parent_frame)
        sep.pack(fill="x", pady=(12,4))
        logged_frame = ctk.CTkFrame(master=parent_frame)
        logged_frame.pack(fill="x", padx=6, pady=(6,6))
        lbl = ctk.CTkLabel(master=logged_frame, text=f"Logged in as: {current}", font=ctk.CTkFont(size=14))
        lbl.pack(side="left", padx=6)
        def do_logout():
            clear_session()
            lbl.configure(text="Logged out.")
            # repopulate the area to allow login again
            render(parent)  # re-render the auth UI fresh
        ctk.CTkButton(master=logged_frame, text="Logout", command=do_logout).pack(side="right", padx=6)

    # If a user is already logged in, show it
    cur = get_current_user()
    if cur:
        show_logged_in_area(container)
