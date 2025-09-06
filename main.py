import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from PIL import Image, ImageTk
from cryptography.fernet import Fernet, InvalidToken
import os
import webbrowser
import shutil
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from email.mime.text import MIMEText
import json
import base64
import subprocess


def create_and_open_project_info():
    html_content = """<!DOCTYPE html>
<html>
<head>
<title>Project Information</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
body { font-family: Arial, Helvetica, sans-serif; background: #fff; margin: 0; padding: 0;}
.logo { width: 90px; float: right; margin: 10px 18px 0 0;}
.container { max-width: 900px; margin: auto; }
h1 { color: #b30000; }
table { width: 100%; border-collapse: collapse; margin-top: 20px; }
th, td { border: 1px solid #ddd; padding: 12px; }
th { background-color: #f2f2f2; }
</style>
</head>
<body>
<div class="container">
    <img src="company_logo.png" alt="Company Logo" class="logo">
    <h1>Project Information</h1>
    <p>This project was developed by 
        <b>N YuvaKiran Reddy</b>, 
        <b>Mr. Kuruva Vinay</b>, 
        <b>Ms. Bondili Sowmya</b>, 
        <b>Mr. Paladugu Revanth Naidu</b>, and 
        <b>Mr. A Sheshan Swarith</b> 
        as part of a <b>Cyber Security Internship</b>.
    </p>
    <table>
        <tr><th>Project Details</th><th>Value</th></tr>
        <tr><td>Project Name</td><td>Image Steganography using LSB</td></tr>
        <tr><td>Project Description</td><td>Hiding Message with Encryption in Image using LSB Algorithm</td></tr>
        <tr><td>Project Start Date</td><td>08-MAY-2023</td></tr>
        <tr><td>Project End Date</td><td>08-JUNE-2023</td></tr>
        <tr><td>Project Status</td><td>Completed</td></tr>
    </table>
    <h2>Developer Details</h2>
    <table>
        <tr><th>Name</th><th>Employee ID</th><th>Email</th></tr>
        <tr><td>N YuvaKiran Reddy</td><td>ST#IS#8125</td><td>yuvakiranreddy7@gmail.com</td></tr>
        <tr><td>Mr. Kuruva Vinay</td><td>ST#IS#8126</td><td>kuruvavinay93@gmail.com</td></tr>
        <tr><td>Ms. Bondili Sowmya</td><td>ST#IS#8147</td><td>22691A3742@mits.ac.in</td></tr>
        <tr><td>Mr. Paladugu Revanth Naidu</td><td>ST#IS#8148</td><td>revanth01986@gmail.com</td></tr>
        <tr><td>Mr. A Sheshan Swarith</td><td>ST#IS#8149</td><td>sheshanswarith07@gmail.com</td></tr>
    </table>
    <h2>Company Details</h2>
    <table>
        <tr><th>Company</th><th>Value</th></tr>
        <tr><td>Name</td><td>Supraja Technologies</td></tr>
        <tr><td>Email</td><td>contact@suprajatechnologies.com</td></tr>
    </table>
</div>
</body>
</html>"""

    out_path = os.path.join(os.getcwd(), "project_info.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    try:
        shutil.copy("company_logo.png", os.path.dirname(out_path))
    except Exception:
        pass
    webbrowser.open("file:///" + out_path.replace("\\", "/"))


# Secure file metadata store filename
HIDDEN_FILES_DB = "hidden_files_db.json"


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Steganography & Secure File Hiding")
        self.root.geometry("680x500")
        self.root.configure(bg="#fff")

        title = tk.Label(root, text="Image Steganography using LSB Algorithm & Secure File Hiding",
                         font=("Arial", 16, "bold"), fg="#b30000", bg="#fff")
        title.pack(pady=12)

        btn_frame = tk.Frame(root, bg="#fff")
        btn_frame.pack(pady=12)

        tk.Button(btn_frame, text="Project Info", width=18, bg="#d90000", fg="white",
                  font=("Arial", 12, "bold"), command=create_and_open_project_info).grid(row=0, column=0, padx=8, pady=5)

        tk.Button(btn_frame, text="Hide Text", width=18, bg="#d90000", fg="white",
                  font=("Arial", 12, "bold"), command=self.show_hide_text_dialog).grid(row=0, column=1, padx=8, pady=5)

        tk.Button(btn_frame, text="Extract Text", width=18, bg="#d90000", fg="white",
                  font=("Arial", 12, "bold"), command=self.show_extract_text_dialog).grid(row=0, column=2, padx=8, pady=5)

        tk.Button(btn_frame, text="Hide File Securely", width=18, bg="#d90000", fg="white",
                  font=("Arial", 12, "bold"), command=self.show_hide_file_dialog).grid(row=1, column=0, padx=8, pady=5)

        tk.Button(btn_frame, text="Unhide File", width=18, bg="#d90000", fg="white",
                  font=("Arial", 12, "bold"), command=self.show_unhide_file_dialog).grid(row=1, column=1, padx=8, pady=5)

        preview_frame = tk.LabelFrame(root, text="Image Preview", font=("Arial", 12), bg="#fff", fg="#b30000",
                                      padx=10, pady=10)
        preview_frame.pack(padx=15, pady=10, fill="both", expand=True)

        self.img_label = tk.Label(preview_frame, text="Select an image to preview", bg="#eee",
                                  width=60, height=12, relief="sunken")
        self.img_label.pack(expand=True, fill="both")

        self.image_preview_ref = None

    def preview_image(self, path):
        """Preview an image in the main window preview label."""
        try:
            img = Image.open(path)
            img.thumbnail((480, 240))
            self.image_preview_ref = ImageTk.PhotoImage(img)
            self.img_label.config(image=self.image_preview_ref, text="")
        except Exception:
            self.img_label.config(image="", text="Could not load image.")

    def show_hide_text_dialog(self):
        dlg = tk.Toplevel(self.root)
        dlg.title("Hide Text in Image")
        dlg.geometry("650x370")
        dlg.configure(bg="#fff")

        tk.Label(dlg, text="Select Image (PNG/BMP):", bg="#fff").grid(row=0, column=0, sticky="w", padx=10, pady=10)
        file_entry = tk.Entry(dlg, width=48)
        file_entry.grid(row=0, column=1, pady=10, padx=5)

        def browse_file():
            path = filedialog.askopenfilename(filetypes=[("PNG/BMP Images", "*.png;*.bmp")])
            if path:
                file_entry.delete(0, tk.END)
                file_entry.insert(0, path)
                self.preview_image(path)

        tk.Button(dlg, text="Browse", command=browse_file, width=14, bg="#d90000", fg="white").grid(row=0, column=2, padx=5)

        tk.Label(dlg, text="Message to Hide:", bg="#fff").grid(row=1, column=0, sticky="w", padx=10, pady=8)
        msg_entry = tk.Entry(dlg, width=60)
        msg_entry.grid(row=1, column=1, columnspan=2, pady=8, padx=5)

        tk.Label(dlg, text="Sender Email:", bg="#fff").grid(row=2, column=0, sticky="w", padx=10, pady=8)
        sender_entry = tk.Entry(dlg, width=60)
        sender_entry.grid(row=2, column=1, columnspan=2, pady=8, padx=5)

        tk.Label(dlg, text="SMTP Password:", bg="#fff").grid(row=3, column=0, sticky="w", padx=10, pady=8)
        smtp_pwd_entry = tk.Entry(dlg, width=60, show="*")
        smtp_pwd_entry.grid(row=3, column=1, columnspan=2, pady=8, padx=5)

        tk.Label(dlg, text="Receiver Email:", bg="#fff").grid(row=4, column=0, sticky="w", padx=10, pady=8)
        receiver_entry = tk.Entry(dlg, width=60)
        receiver_entry.grid(row=4, column=1, columnspan=2, pady=8, padx=5)

        def hide_text_action():
            file_path = file_entry.get()
            message = msg_entry.get()
            sender_email = sender_entry.get()
            smtp_password = smtp_pwd_entry.get()
            receiver_email = receiver_entry.get()

            if not (file_path and message and sender_email and smtp_password and receiver_email):
                messagebox.showerror("Error", "All fields are required!")
                return

            output_path = os.path.splitext(file_path)[0] + "_steg.png"
            try:
                key = Fernet.generate_key()
                f = Fernet(key)
                enc_msg = f.encrypt(message.encode())
                img = Image.open(file_path).convert('RGB')
                pixels = list(img.getdata())
                width, height = img.size
                secret_msg_str = enc_msg.decode(errors='ignore') + '\n'
                binary_secret = ''.join(format(ord(c), '08b') for c in secret_msg_str)
                remainder = len(binary_secret) % 3
                if remainder:
                    binary_secret += '0' * (3 - remainder)
                if len(binary_secret) > len(pixels) * 3:
                    raise ValueError("Message too large for this image.")
                new_pixels, idx = [], 0
                for px in pixels:
                    r, g, b = px
                    r = (r & ~1) | int(binary_secret[idx]) if idx < len(binary_secret) else r
                    g = (g & ~1) | int(binary_secret[idx + 1]) if idx + 1 < len(binary_secret) else g
                    b = (b & ~1) | int(binary_secret[idx + 2]) if idx + 2 < len(binary_secret) else b
                    new_pixels.append((r, g, b))
                    idx += 3
                    if idx >= len(binary_secret):
                        new_pixels += pixels[len(new_pixels):]
                        break
                img2 = Image.new("RGB", (width, height))
                img2.putdata(new_pixels)
                img2.save(output_path)

                # Email the key and the encrypted image
                subject = 'The Key and Encrypted Image'
                mail_text = 'The Key for Encrypted Image is:\n' + key.decode()
                msg = MIMEMultipart()
                msg['From'] = sender_email
                msg['To'] = receiver_email
                msg['Subject'] = subject
                with open(output_path, "rb") as att:
                    part = MIMEApplication(att.read(), Name=os.path.basename(output_path))
                part['Content-Disposition'] = f'attachment; filename={os.path.basename(output_path)}'
                msg.attach(part)
                msg.attach(MIMEText(mail_text, 'plain'))
                smtp_server = 'smtp.gmail.com'
                smtp_port = 587
                server = smtplib.SMTP(smtp_server, smtp_port)
                server.starttls()
                server.login(sender_email, smtp_password)
                server.send_message(msg)
                server.quit()

                messagebox.showinfo("Done", "Hidden, encrypted, and sent!\nKey emailed to recipient.")
                self.preview_image(output_path)
                dlg.destroy()

            except Exception as e:
                messagebox.showerror("Error", f"{e}")

        tk.Button(dlg, text="Hide Text", font=('Arial', 12, 'bold'), bg="#d90000", fg='white',
                  width=32, command=hide_text_action).grid(row=5, column=0, columnspan=3, pady=18)

    def show_extract_text_dialog(self):
        dlg = tk.Toplevel(self.root)
        dlg.title("Extract Text from Image")
        dlg.geometry("650x240")
        dlg.configure(bg="#fff")

        tk.Label(dlg, text="Select Encrypted Image (PNG/BMP):", bg="#fff").grid(row=0, column=0, padx=10, pady=12, sticky="w")
        file_entry = tk.Entry(dlg, width=48)
        file_entry.grid(row=0, column=1, pady=12, padx=5)

        def browse_file():
            path = filedialog.askopenfilename(filetypes=[("PNG/BMP Images", "*.png;*.bmp")])
            if path:
                file_entry.delete(0, tk.END)
                file_entry.insert(0, path)
                self.preview_image(path)

        tk.Button(dlg, text="Browse", command=browse_file, width=14, bg="#d90000", fg="white").grid(row=0, column=2, padx=5)

        tk.Label(dlg, text="Enter Decryption Key:", bg="#fff").grid(row=1, column=0, padx=10, sticky="w")
        key_entry = tk.Entry(dlg, width=56, show="*")
        key_entry.grid(row=1, column=1, columnspan=2, pady=15, padx=5)

        def extract_text_action():
            file_path = file_entry.get()
            user_key = key_entry.get()
            if not file_path or not user_key:
                messagebox.showerror("Error", "Both fields required!")
                return
            try:
                f = Fernet(user_key.encode())
                img = Image.open(file_path)
                pixels = list(img.getdata())
                binary_secret = ""
                for px in pixels:
                    r, g, b = px
                    binary_secret += format(r, '08b')[-1]
                    binary_secret += format(g, '08b')[-1]
                    binary_secret += format(b, '08b')[-1]
                tempstr = ""
                for i in range(0, len(binary_secret), 8):
                    byte = binary_secret[i:i + 8]
                    char = chr(int(byte, 2))
                    if char == "\n":
                        break
                    tempstr += char
                encrypted_message = tempstr.encode()
                decrypted = f.decrypt(encrypted_message).decode()
                messagebox.showinfo("Extracted Text", decrypted)
                self.preview_image(file_path)
                dlg.destroy()
            except InvalidToken:
                messagebox.showerror("Error", "Invalid Key. Decryption failed.")
            except Exception as e:
                messagebox.showerror("Error", f"Extraction failed: {e}")

        tk.Button(dlg, text="Extract Text", font=('Arial', 12, 'bold'), bg="#d90000", fg='white',
                  width=32, command=extract_text_action).grid(row=3, column=0, columnspan=3, pady=18)

    ############ Secure File Hiding with Key and Clue Workflow #############

    def load_hidden_files_db(self):
        if not os.path.isfile(HIDDEN_FILES_DB):
            return {}
        try:
            with open(HIDDEN_FILES_DB, "r") as f:
                return json.load(f)
        except Exception:
            return {}

    def save_hidden_files_db(self, db):
        try:
            with open(HIDDEN_FILES_DB, "w") as f:
                json.dump(db, f, indent=2)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save hidden files database: {e}")

    def encrypt_key(self, key_plain):
        """Encrypt the key using a generated Fernet key and then base64 encode for storage."""
        fernet_key = Fernet.generate_key()
        fernet = Fernet(fernet_key)
        enc_key = fernet.encrypt(key_plain.encode())
        # Store fernet_key and encrypted key both, base64 encoded to keep JSON safe
        return base64.b64encode(fernet_key).decode(), base64.b64encode(enc_key).decode()

    def decrypt_key(self, fernet_key_b64, enc_key_b64):
        try:
            fernet_key = base64.b64decode(fernet_key_b64)
            enc_key = base64.b64decode(enc_key_b64)
            fernet = Fernet(fernet_key)
            return fernet.decrypt(enc_key).decode()
        except Exception:
            return None

    def show_hide_file_dialog(self):
        dlg = tk.Toplevel(self.root)
        dlg.title("Hide File Securely")
        dlg.geometry("650x270")
        dlg.configure(bg="#fff")

        tk.Label(dlg, text="Select File to Hide:", bg="#fff").grid(row=0, column=0, sticky="w", padx=10, pady=10)
        file_entry = tk.Entry(dlg, width=48)
        file_entry.grid(row=0, column=1, pady=10, padx=5)

        def browse_file():
            path = filedialog.askopenfilename()
            if path:
                file_entry.delete(0, tk.END)
                file_entry.insert(0, path)

        tk.Button(dlg, text="Browse", command=browse_file, width=14, bg="#d90000", fg="white").grid(row=0, column=2, padx=5)

        tk.Label(dlg, text="Enter Secret Key (Password):", bg="#fff").grid(row=1, column=0, sticky="w", padx=10, pady=10)
        key_entry = tk.Entry(dlg, width=56, show="*")
        key_entry.grid(row=1, column=1, columnspan=2, pady=10, padx=5)

        tk.Label(dlg, text="Enter Clue / Hint:", bg="#fff").grid(row=2, column=0, sticky="w", padx=10, pady=10)
        clue_entry = tk.Entry(dlg, width=56)
        clue_entry.grid(row=2, column=1, columnspan=2, pady=10, padx=5)

        def hide_file_action():
            file_path = file_entry.get()
            key = key_entry.get()
            clue = clue_entry.get()

            if not (file_path and key and clue):
                messagebox.showerror("Error", "All fields are required!")
                return

            if not os.path.isfile(file_path):
                messagebox.showerror("Error", "Selected file does not exist!")
                return

            # Use Windows 'attrib +h' command to hide the file
            try:
                subprocess.run(['attrib', '+h', file_path], shell=True, check=True)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to hide file: {e}")
                return

            db = self.load_hidden_files_db()
            if file_path in db:
                messagebox.showwarning("Warning", "File already hidden and stored in DB.")
                return

            # Encrypt the key for storage
            fernet_key_enc, enc_key_enc = self.encrypt_key(key)

            db[file_path] = {
                "clue": clue,
                "fernet_key": fernet_key_enc,
                "encrypted_key": enc_key_enc
            }

            self.save_hidden_files_db(db)

            messagebox.showinfo("Success", "File hidden securely!\nYou can unhide it using Unhide File option.")
            dlg.destroy()

        tk.Button(dlg, text="Hide File", font=('Arial', 12, 'bold'), bg="#d90000", fg='white',
                  width=32, command=hide_file_action).grid(row=3, column=0, columnspan=3, pady=18)

    def show_unhide_file_dialog(self):
        dlg = tk.Toplevel(self.root)
        dlg.title("Unhide File Securely")
        dlg.geometry("700x350")
        dlg.configure(bg="#fff")

        db = self.load_hidden_files_db()
        if not db:
            messagebox.showinfo("Info", "No hidden files found in the database.")
            dlg.destroy()
            return

        tk.Label(dlg, text="Select Hidden File by Clue:", bg="#fff").pack(pady=8)

        # Create a listbox with clues and filenames visible
        listbox_frame = tk.Frame(dlg, bg="#fff")
        listbox_frame.pack(pady=8, fill="both", expand=True)

        scrollbar = tk.Scrollbar(listbox_frame, orient="vertical")
        listbox = tk.Listbox(listbox_frame, yscrollcommand=scrollbar.set, width=80, height=10)
        scrollbar.config(command=listbox.yview)
        scrollbar.pack(side="right", fill="y")
        listbox.pack(side="left", fill="both", expand=True)

        files_list = list(db.items())  # list of (file_path, details)
        for idx, (fname, details) in enumerate(files_list):
            clue = details.get("clue", "")
            # Show clue and file basename together for clarity
            listbox.insert(tk.END, f"{idx + 1}. Clue: {clue} - File: {os.path.basename(fname)}")

        tk.Label(dlg, text="Enter Secret Key (Password):", bg="#fff").pack(pady=6)
        key_entry = tk.Entry(dlg, width=60, show="*")
        key_entry.pack(pady=6)

        def unhide_file_action():
            selection = listbox.curselection()
            if not selection:
                messagebox.showerror("Error", "Please select a hidden file from the list.")
                return
            user_key = key_entry.get()
            if not user_key:
                messagebox.showerror("Error", "Please enter the secret key.")
                return

            index = selection[0]
            file_path, details = files_list[index]

            # Decrypt stored key to verify
            stored_key = self.decrypt_key(details["fernet_key"], details["encrypted_key"])
            if stored_key is None or stored_key != user_key:
                messagebox.showerror("Error", "Incorrect key. Access denied.")
                return

            # Unhide the file using Windows command 'attrib -h'
            try:
                subprocess.run(['attrib', '-h', file_path], shell=True, check=True)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to unhide file: {e}")
                return

            # Remove from DB and save
            del db[file_path]
            self.save_hidden_files_db(db)

            messagebox.showinfo("Success", f"File '{os.path.basename(file_path)}' has been unhidden successfully!")
            dlg.destroy()

        tk.Button(dlg, text="Unhide File", font=('Arial', 12, 'bold'), bg="#d90000", fg='white',
                  width=32, command=unhide_file_action).pack(pady=18)


if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
