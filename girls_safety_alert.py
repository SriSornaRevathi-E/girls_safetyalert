import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageTk
import datetime
from plyer import notification
import os

# ---------------------- Functions ---------------------- #
def validate_login():
    username = username_entry.get()
    password = password_entry.get()
    if password == "12345":
        login_window.destroy()
        open_main_window()
    else:
        messagebox.showerror("Login Failed", "Invalid password! Use 12345")

def send_alert():
    name = name_entry.get()
    location = location_entry.get()
    contact = contact_entry.get()
    reason = reason_combobox.get()

    if not name or not location or not contact or not reason:
        messagebox.showwarning("Incomplete", "Please fill all fields.")
        return

    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    alert_msg = f"\U0001F4F2 Message sent to {contact}\n\n\U0001F198 ALERT!\nName: {name}\nLocation: {location}\nReason: {reason}\nTime: {now}"

    # Simulate sending message
    message_output.config(state="normal")
    message_output.insert(tk.END, alert_msg + "\n\n")
    message_output.config(state="disabled")
    status_label.config(text="Last alert sent at: " + now)
    
    # Save to timestamped log file
    save_to_file(name, location, contact, reason, now)

    # Show notification on PC
    try:
        notification.notify(
            title="\U0001F198 Girls' Safety Alert",
            message=f"{name} needs help at {location}!\nReason: {reason}",
            timeout=7
        )
    except Exception as e:
        messagebox.showerror("Notification Error", str(e))

    # Simulate audio recording
    try:
        with open("recorded_audio_log.txt", "a") as f:
            f.write(f"Simulated audio recording for {name} at {now}\n")
    except:
        pass

    # Auto-reset form after alert
    reset_form()

def save_to_file(name, location, contact, reason, timestamp):
    filename = f"alerts_{datetime.datetime.now().strftime('%Y%m%d')}.txt"
    with open(filename, "a") as file:
        file.write(f"{timestamp} | {name} | {location} | {contact} | {reason}\n")

def reset_form():
    name_entry.delete(0, tk.END)
    location_entry.delete(0, tk.END)
    contact_entry.delete(0, tk.END)
    reason_combobox.set("")

def open_main_window():
    global name_entry, location_entry, contact_entry, reason_combobox, status_label, message_output

    main_window = tk.Tk()
    main_window.title("Girls' Safety Alert App")
    main_window.geometry("460x600")
    main_window.configure(bg="#f9f9f9")

    # Title
    tk.Label(main_window, text="\U0001F6A8 Girls' Safety Alert Form", font=("Helvetica", 16, "bold"), bg="#f9f9f9", fg="#c0392b").pack(pady=10)

    # Description
    tk.Label(main_window, text="A smart alert system designed for girls' safety in any area.", font=("Arial", 9, "italic"), bg="#f9f9f9", fg="#555").pack(pady=3)

    # Name
    tk.Label(main_window, text="Name:", font=("Arial", 10, "bold"), bg="#f9f9f9").pack()
    name_entry = tk.Entry(main_window, width=40)
    name_entry.pack(pady=5)

    # Location
    tk.Label(main_window, text="Location:", font=("Arial", 10, "bold"), bg="#f9f9f9").pack()
    location_entry = tk.Entry(main_window, width=40)
    location_entry.pack(pady=5)

    # Emergency Contact
    tk.Label(main_window, text="Emergency Contact:", font=("Arial", 10, "bold"), bg="#f9f9f9").pack()
    contact_entry = tk.Entry(main_window, width=40)
    contact_entry.pack(pady=5)

    # Reason Dropdown
    tk.Label(main_window, text="Reason for Alert:", font=("Arial", 10, "bold"), bg="#f9f9f9").pack()
    reason_combobox = ttk.Combobox(main_window, values=["Following", "Harassment", "Feeling Unsafe", "Other"], state="readonly", width=37)
    reason_combobox.pack(pady=5)

    # Buttons
    tk.Button(main_window, text="Send Alert", command=send_alert, bg="#e74c3c", fg="white", font=("Arial", 11, "bold"), width=15).pack(pady=10)
    tk.Button(main_window, text="Reset", command=reset_form, bg="#bdc3c7", font=("Arial", 10), width=15).pack(pady=5)

    # Message Output
    tk.Label(main_window, text="\U0001F4E8 Message Log:", font=("Arial", 10, "bold"), bg="#f9f9f9").pack(pady=(10, 0))
    message_output = tk.Text(main_window, height=8, width=55, state="disabled", bg="#fff9f0", fg="#2c3e50", font=("Consolas", 10))
    message_output.pack(pady=5)

    # Status bar
    status_label = tk.Label(main_window, text="Welcome to the Alert System", bd=1, relief=tk.SUNKEN, anchor=tk.W, bg="#f9f9f9", font=("Arial", 9, "italic"))
    status_label.pack(side=tk.BOTTOM, fill=tk.X, pady=10)

    main_window.mainloop()

# ---------------------- LOGIN WINDOW ---------------------- #
login_window = tk.Tk()
login_window.title("Login - Girls' Safety App")
login_window.geometry("340x420")
login_window.configure(bg="#fff1f1")

# Logo (Optional)
try:
    logo_image = Image.open("D:/intern/logo.png")
    logo_image = logo_image.resize((120, 120))
    logo_photo = ImageTk.PhotoImage(logo_image)
    tk.Label(login_window, image=logo_photo, bg="#fff1f1").pack(pady=10)
except:
    pass

# Login form
tk.Label(login_window, text="\U0001F510 Login", font=("Helvetica", 16, "bold"), bg="#fff1f1", fg="#c0392b").pack(pady=5)

frame = tk.Frame(login_window, bg="#fff1f1")
frame.pack(pady=5)

tk.Label(frame, text="\U0001F464 Username:", font=("Arial", 10, "bold"), bg="#fff1f1").grid(row=0, column=0, sticky="w", padx=5, pady=2)
username_entry = tk.Entry(frame, width=25, font=("Arial", 10))
username_entry.grid(row=0, column=1, pady=2)

tk.Label(frame, text="\U0001F511 Password:", font=("Arial", 10, "bold"), bg="#fff1f1").grid(row=1, column=0, sticky="w", padx=5, pady=2)
password_entry = tk.Entry(frame, show="*", width=25, font=("Arial", 10, "bold"), fg="red", bg="#f0f0f0")
password_entry.grid(row=1, column=1, pady=2)

tk.Label(login_window, text="Hint: Password is 12345", font=("Arial", 9), bg="#fff1f1", fg="gray").pack(pady=3)

tk.Button(login_window, text="\U0001F6AA Login", command=validate_login, bg="#e74c3c", fg="white", font=("Arial", 11, "bold"), width=15).pack(pady=20)

login_window.mainloop()
