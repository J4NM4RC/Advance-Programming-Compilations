
import tkinter as tk
from tkinter import messagebox
import json
import re
import os
import hashlib
import secrets

# ==========================================
# SETTINGS
# ==========================================

BG_COLOR = "lightblue"
FRAME_BG = "white"
HEADING_COLOR = "#57a1f8"
TEXT_COLOR = "black"

HEADING_FONT = ("Arial", 24, "bold")
LABEL_FONT = ("Arial", 11)
BUTTON_FONT = ("Arial", 11, "bold")

users_file = "users.json"

MAX_ATTEMPTS = 3
incorrect_attempts = 0


# ==========================================
# USER DATA
# ==========================================

def load_users():
    if not os.path.exists(users_file):
        return []

    try:
        with open(users_file, "r") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        messagebox.showerror(
            "File Error",
            "Unable to read users.json."
        )
        return []


def save_users():
    try:
        with open(users_file, "w") as file:
            json.dump(users, file, indent=4)
    except OSError:
        messagebox.showerror(
            "File Error",
            "Unable to save user information."
        )


users = load_users()


# ==========================================
# PASSWORD SECURITY
# ==========================================

def hash_password(password, salt=None):
    if salt is None:
        salt = secrets.token_hex(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        200000
    ).hex()

    return salt, hashed


def verify_password(user, password):
    # Support old accounts containing plain-text passwords.
    if "password_hash" not in user:
        if user.get("password") == password:
            salt, hashed = hash_password(password)

            user["salt"] = salt
            user["password_hash"] = hashed
            user.pop("password", None)

            save_users()
            return True

        return False

    salt = user.get("salt", "")
    stored_hash = user.get("password_hash", "")

    try:
        _, entered_hash = hash_password(password, salt)
        return secrets.compare_digest(
            entered_hash,
            stored_hash
        )
    except (ValueError, TypeError):
        return False


# ==========================================
# VALIDATION
# ==========================================

def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def find_user(username):
    for user in users:
        if user.get("username", "").lower() == username.lower():
            return user
    return None


# ==========================================
# SIGN UP
# ==========================================

def register():

    signup_window = tk.Toplevel(root)
    signup_window.title("Sign Up Form")
    signup_window.geometry("925x500+300+200")
    signup_window.configure(bg=BG_COLOR)
    signup_window.resizable(False, False)

    frame = tk.Frame(
        signup_window,
        bg=FRAME_BG,
        padx=25,
        pady=20,
        relief="raised",
        bd=5
    )
    frame.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(
        frame,
        text="Create an Account",
        fg=HEADING_COLOR,
        bg=FRAME_BG,
        font=HEADING_FONT
    ).grid(row=0, column=0, columnspan=2, pady=(0, 20))

    # Username
    tk.Label(
        frame,
        text="Username:",
        font=LABEL_FONT,
        bg=FRAME_BG
    ).grid(row=1, column=0, sticky="w", padx=10, pady=10)

    username_entry = tk.Entry(frame, width=30)
    username_entry.grid(row=1, column=1, padx=10, pady=10)

    # Password
    tk.Label(
        frame,
        text="Password:",
        font=LABEL_FONT,
        bg=FRAME_BG
    ).grid(row=2, column=0, sticky="w", padx=10, pady=10)

    password_entry = tk.Entry(frame, width=30, show="*")
    password_entry.grid(row=2, column=1, padx=10, pady=10)

    # Confirm Password
    tk.Label(
        frame,
        text="Confirm Password:",
        font=LABEL_FONT,
        bg=FRAME_BG
    ).grid(row=3, column=0, sticky="w", padx=10, pady=10)

    confirm_entry = tk.Entry(frame, width=30, show="*")
    confirm_entry.grid(row=3, column=1, padx=10, pady=10)

    # Email
    tk.Label(
        frame,
        text="Email:",
        font=LABEL_FONT,
        bg=FRAME_BG
    ).grid(row=4, column=0, sticky="w", padx=10, pady=10)

    email_entry = tk.Entry(frame, width=30)
    email_entry.grid(row=4, column=1, padx=10, pady=10)

    # Show Password
    show_var = tk.BooleanVar(value=False)

    def toggle_password():
        visibility = "" if show_var.get() else "*"
        password_entry.config(show=visibility)
        confirm_entry.config(show=visibility)

    tk.Checkbutton(
        frame,
        text="Show Password",
        variable=show_var,
        command=toggle_password,
        bg=FRAME_BG,
        fg=HEADING_COLOR
    ).grid(row=5, column=0, columnspan=2)

    # Register function
    def sign_up():

        username = username_entry.get().strip()
        password = password_entry.get()
        confirm = confirm_entry.get()
        email = email_entry.get().strip()

        if not username or not password or not confirm or not email:
            messagebox.showerror(
                "Error",
                "All fields are required!",
                parent=signup_window
            )
            return

        if password != confirm:
            messagebox.showerror(
                "Error",
                "Passwords do not match!",
                parent=signup_window
            )
            return

        if len(password) < 6:
            messagebox.showerror(
                "Error",
                "Password must contain at least 6 characters.",
                parent=signup_window
            )
            return

        if not is_valid_email(email):
            messagebox.showerror(
                "Error",
                "Please enter a valid email address!",
                parent=signup_window
            )
            return

        # Check duplicate username and email
        for existing_user in users:
            if existing_user.get("username", "").lower() == username.lower():
                messagebox.showerror(
                    "Error",
                    "Username already exists!",
                    parent=signup_window
                )
                return

            if existing_user.get("email", "").lower() == email.lower():
                messagebox.showerror(
                    "Error",
                    "Email already exists!",
                    parent=signup_window
                )
                return

        salt, hashed = hash_password(password)

        new_user = {
            "username": username,
            "email": email,
            "salt": salt,
            "password_hash": hashed
        }

        users.append(new_user)
        save_users()

        messagebox.showinfo(
            "Success",
            "Account successfully created!",
            parent=signup_window
        )

        signup_window.destroy()

    tk.Button(
        frame,
        text="Sign Up",
        width=15,
        command=sign_up,
        bg=HEADING_COLOR,
        fg="white",
        font=BUTTON_FONT,
        border=0
    ).grid(row=6, column=0, columnspan=2, pady=20)

    tk.Label(
        signup_window,
        text="© 2024 Advance Programming. All Rights Reserved.",
        bg=BG_COLOR,
        fg="gray"
    ).pack(side="bottom", pady=10)


# ==========================================
# PASSWORD RECOVERY
# ==========================================

def retrieve_password():

    recovery_window = tk.Toplevel(root)
    recovery_window.title("Password Recovery")
    recovery_window.geometry("925x500+300+200")
    recovery_window.configure(bg=BG_COLOR)
    recovery_window.resizable(False, False)

    frame = tk.Frame(
        recovery_window,
        width=380,
        height=300,
        bg="white",
        relief="raised",
        bd=5
    )
    frame.place(relx=0.5, rely=0.5, anchor="center")

    frame.pack_propagate(False)

    tk.Label(
        frame,
        text="Password Recovery",
        fg=HEADING_COLOR,
        bg="white",
        font=("Arial", 20, "bold")
    ).pack(pady=20)

    tk.Label(
        frame,
        text="Enter your registered email:",
        bg="white"
    ).pack()

    email_entry = tk.Entry(frame, width=35)
    email_entry.pack(pady=10)

    tk.Label(
        frame,
        text="Enter your new password:",
        bg="white"
    ).pack()

    new_password_entry = tk.Entry(
        frame,
        width=35,
        show="*"
    )
    new_password_entry.pack(pady=10)

    def reset_password():

        email = email_entry.get().strip()
        new_password = new_password_entry.get()

        if not email or not new_password:
            messagebox.showerror(
                "Error",
                "Please fill in all fields.",
                parent=recovery_window
            )
            return

        if not is_valid_email(email):
            messagebox.showerror(
                "Error",
                "Please enter a valid email.",
                parent=recovery_window
            )
            return

        if len(new_password) < 6:
            messagebox.showerror(
                "Error",
                "Password must contain at least 6 characters.",
                parent=recovery_window
            )
            return

        for user in users:

            if user.get("email", "").lower() == email.lower():

                salt, hashed = hash_password(new_password)

                user["salt"] = salt
                user["password_hash"] = hashed
                user.pop("password", None)

                save_users()

                messagebox.showinfo(
                    "Success",
                    "Your password has been reset!",
                    parent=recovery_window
                )

                recovery_window.destroy()
                return

        messagebox.showerror(
            "Error",
            "Email address not found!",
            parent=recovery_window
        )

    tk.Button(
        frame,
        text="Reset Password",
        width=25,
        pady=8,
        bg=HEADING_COLOR,
        fg="white",
        command=reset_password,
        border=0
    ).pack(pady=15)


# ==========================================
# MAIN LOGIN WINDOW
# ==========================================

root = tk.Tk()
root.title("Advance Programming")
root.geometry("925x500+300+200")
root.configure(bg=BG_COLOR)
root.resizable(False, False)

frame = tk.Frame(
    root,
    width=350,
    height=350,
    bg="white",
    relief="raised",
    bd=5
)
frame.place(relx=0.5, rely=0.5, anchor="center")

heading = tk.Label(
    frame,
    text="Log In",
    fg=HEADING_COLOR,
    bg="white",
    font=HEADING_FONT
)
heading.place(x=110, y=10)


# ==========================================
# USERNAME ENTRY
# ==========================================

user = tk.Entry(frame, width=35, font=("Arial", 11))
user.place(x=30, y=80)
user.insert(0, "Username")


def username_focus_in(event):
    if user.get() == "Username":
        user.delete(0, tk.END)


def username_focus_out(event):
    if not user.get():
        user.insert(0, "Username")


user.bind("<FocusIn>", username_focus_in)
user.bind("<FocusOut>", username_focus_out)


# ==========================================
# PASSWORD ENTRY
# ==========================================

password = tk.Entry(
    frame,
    width=35,
    font=("Arial", 11)
)
password.place(x=30, y=150)
password.insert(0, "Password")


def password_focus_in(event):
    if password.get() == "Password":
        password.delete(0, tk.END)
        password.config(show="*")


def password_focus_out(event):
    if not password.get():
        password.config(show="")
        password.insert(0, "Password")


password.bind("<FocusIn>", password_focus_in)
password.bind("<FocusOut>", password_focus_out)


# ==========================================
# LOGIN ATTEMPTS
# ==========================================

def disable_form():

    user.config(state=tk.DISABLED)
    password.config(state=tk.DISABLED)

    sign_in_button.config(state=tk.DISABLED)
    sign_up_button.config(state=tk.DISABLED)

    messagebox.showerror(
        "Too Many Attempts",
        "You have reached the maximum number of login attempts."
    )


# ==========================================
# SIGN IN
# ==========================================

def signin():

    global incorrect_attempts

    if incorrect_attempts >= MAX_ATTEMPTS:
        return

    username = user.get().strip()
    password_value = password.get()

    if username == "" or username == "Username":
        messagebox.showerror(
            "Invalid",
            "Username is required!"
        )
        return

    if password_value == "" or password_value == "Password":
        messagebox.showerror(
            "Invalid",
            "Password is required!"
        )
        return

    account = find_user(username)

    if account and verify_password(account, password_value):

        incorrect_attempts = 0

        messagebox.showinfo(
            "Login Successful",
            f"Welcome, {account['username']}!"
        )

        screen = tk.Toplevel(root)
        screen.title("App")
        screen.geometry("925x500+300+200")
        screen.configure(bg="white")

        tk.Label(
            screen,
            text="Hello! Welcome to Python Programming",
            bg="white",
            font=("Arial", 25, "bold")
        ).pack(expand=True)

        def close_app():
            screen.destroy()
            root.destroy()

        screen.protocol("WM_DELETE_WINDOW", close_app)

        root.withdraw()

    else:

        incorrect_attempts += 1

        remaining = MAX_ATTEMPTS - incorrect_attempts

        if remaining > 0:
            messagebox.showerror(
                "Invalid Login",
                f"Incorrect username or password.\n"
                f"Attempts remaining: {remaining}"
            )
        else:
            disable_form()


# ==========================================
# SHOW / HIDE PASSWORD
# ==========================================

show_password_var = tk.BooleanVar(value=False)


def toggle_password_visibility():

    if show_password_var.get():

        if password.get() != "Password":
            password.config(show="")

    else:

        if password.get() != "Password":
            password.config(show="*")


show_password_checkbox = tk.Checkbutton(
    frame,
    text="Show Password",
    variable=show_password_var,
    bg="white",
    fg=HEADING_COLOR,
    command=toggle_password_visibility
)
show_password_checkbox.place(x=30, y=180)


# ==========================================
# FORGOT PASSWORD
# ==========================================

forgot_password = tk.Button(
    frame,
    width=20,
    text="Forgot Password?",
    border=0,
    bg="white",
    command=retrieve_password,
    cursor="hand2",
    fg=HEADING_COLOR
)
forgot_password.place(x=195, y=181)


# ==========================================
# LOGIN BUTTON
# ==========================================

sign_in_button = tk.Button(
    frame,
    width=39,
    pady=10,
    text="Sign in",
    bg=HEADING_COLOR,
    fg="white",
    border=0,
    command=signin
)
sign_in_button.place(x=35, y=210)


# ==========================================
# SIGN UP BUTTON
# ==========================================

label = tk.Label(
    frame,
    text="Don't have an account?",
    fg="black",
    bg="white",
    font=("Arial", 9)
)
label.place(x=75, y=270)


sign_up_button = tk.Button(
    frame,
    width=6,
    text="Sign up",
    border=0,
    command=register,
    bg="white",
    cursor="hand2",
    fg=HEADING_COLOR
)
sign_up_button.place(x=215, y=270)


# ==========================================
# FOOTER
# ==========================================

footer = tk.Label(
    root,
    text="© 2024 Advance Programming. All Rights Reserved.",
    bg=BG_COLOR,
    fg="gray",
    font=("Arial", 10)
)
footer.pack(side="bottom", pady=10)


# ==========================================
# RUN APPLICATION
# ==========================================

root.mainloop()
