from __future__ import annotations

import tkinter as tk


ROLE = "operations_manager"
ROLE_NAME = "OPERATIONS MANAGER"


def open_page(parent, user_data):

    window = tk.Toplevel(parent)

    window.title(
        f"SDA - {ROLE_NAME}"
    )

    window.geometry(
        "1100x700"
    )

    window.minsize(
        900,
        600
    )

    # ========================================================
    # HEADER
    # ========================================================

    header = tk.Frame(
        window,
        bg="#172033",
        height=75
    )

    header.pack(
        fill="x"
    )

    title = tk.Label(
        header,
        text=f"SDA | {ROLE_NAME}",
        bg="#172033",
        fg="white",
        font=("Segoe UI", 20, "bold")
    )

    title.pack(
        side="left",
        padx=25,
        pady=20
    )

    username = user_data.get(
        "username",
        "unknown"
    )

    role = user_data.get(
        "role",
        ROLE
    )

    account = tk.Label(
        header,
        text=f"{username} | {role}",
        bg="#172033",
        fg="#B8C4D9",
        font=("Segoe UI", 10)
    )

    account.pack(
        side="right",
        padx=25
    )

    # ========================================================
    # BODY
    # ========================================================

    body = tk.Frame(
        window,
        bg="#F4F6F9"
    )

    body.pack(
        fill="both",
        expand=True
    )

    title_label = tk.Label(
        body,
        text=f"{ROLE_NAME} PORTAL",
        bg="#F4F6F9",
        fg="#172033",
        font=("Segoe UI", 26, "bold")
    )

    title_label.pack(
        pady=(70, 10)
    )

    information = tk.Label(
        body,
        text=(
            f"Username : {username}\\n"
            f"Role     : {role}\\n\\n"
            "Authentication successful.\\n"
            "Role dashboard loaded successfully."
        ),
        bg="#F4F6F9",
        fg="#475569",
        font=("Segoe UI", 12)
    )

    information.pack(
        pady=10
    )

    return window
