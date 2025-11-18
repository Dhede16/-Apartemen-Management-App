import tkinter as tk
from PIL import Image, ImageTk
import subprocess  
import sys
import os

def butt_pelanggan() :
    # Dapatkan folder di mana file utama ini berada
    base_dir = os.path.dirname(os.path.abspath(__file__))

    # Gabungkan dengan nama file yang ingin dijalankan
    filepath1 = os.path.join(base_dir, "pelanggan.py")

    # Jalankan file Python tanpa menutup window utama
    subprocess.Popen([sys.executable, filepath1])

def butt_sewa() :
    # Dapatkan folder di mana file utama ini berada
    base_dir = os.path.dirname(os.path.abspath(__file__))

    # Gabungkan dengan nama file yang ingin dijalankan
    filepath2 = os.path.join(base_dir, "sewa.py")

    # Jalankan file Python tanpa menutup window utama
    subprocess.Popen([sys.executable, filepath2])

def butt_unit_pelanggan() :
    # Dapatkan folder di mana file utama ini berada
    base_dir = os.path.dirname(os.path.abspath(__file__))

    # Gabungkan dengan nama file yang ingin dijalankan
    filepath3 = os.path.join(base_dir, "unit_apartemen.py")

    # Jalankan file Python tanpa menutup window utama
    subprocess.Popen([sys.executable, filepath3])

def keluar() : 
    root.destroy()

# === Window Aplikasi ===
root = tk.Tk()
root.title("MANAGEMENT APARTEMENT")
root.geometry("800x600")
root.resizable(False, False)

# Background window
bg_color = "#EEEEEE"
root.configure(bg=bg_color)

# === Frame Utama (untuk label + tombol) ===
main_frame = tk.Frame(root, bg=bg_color)
main_frame.place(relx=0.5, rely=0.5, anchor="center")  # posisi frame di tengah window

# === Masukkan Gambar PNG ===
base_dir = os.path.dirname(os.path.abspath(__file__))   # Folder Script
project_dir = os.path.dirname(base_dir)                 # Naik satu tingkat ke Project Basisdata Apartemen
img_path = os.path.join(project_dir, "img", "Apartment-PNG-Picture.png")

try:
    image = Image.open(img_path)
    image = image.resize((250, 250))
    photo = ImageTk.PhotoImage(image)

except FileNotFoundError:
    photo = None
    
img_label = tk.Label(main_frame, image=photo, bg=bg_color)
img_label.pack(pady=(0, 20))  # jarak 20px di bawah gambar

# === TULISAN ===
label = tk.Label(main_frame, text="MANAGEMENT APARTEMEN",
                 font=("Anton", 20, "bold"), bg=bg_color, fg="black")
label.pack(pady=(0, 30))  # jarak bawah 30 px sebelum tombol

# === Frame untuk tombol ===
frame_tombol = tk.Frame(main_frame, bg=bg_color)
frame_tombol.pack()  # otomatis berada di bawah label

# Ukuran tombol
btn_width = 15
btn_height = 2

# === Tombol-tombol ===
btn1 = tk.Button(frame_tombol, text="PELANGGAN", width=btn_width, height=btn_height, bg=bg_color, 
                 command = butt_pelanggan)
btn1.pack(side=tk.LEFT, padx=20)

btn2 = tk.Button(frame_tombol, text="UNIT APARTMEN", width=btn_width, height=btn_height, bg=bg_color, 
                 command = butt_unit_pelanggan)
btn2.pack(side=tk.LEFT, padx=20)

btn3 = tk.Button(frame_tombol, text="SEWA", width=btn_width, height=btn_height, bg=bg_color, 
                 command = butt_sewa)
btn3.pack(side=tk.LEFT, padx=20)

btn4 = tk.Button(frame_tombol, text="KELUAR", width=btn_width, height=btn_height, bg=bg_color, fg = "red", 
                 command=keluar)
btn4.pack(side=tk.LEFT, padx=20)

root.mainloop()