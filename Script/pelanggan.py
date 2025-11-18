import mysql.connector
from tkinter import *
from tkinter import ttk, messagebox
from mysql.connector import Error
import tkinter as tk

# ================= KONEKSI DATABASE =================
def koneksi():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="dbapartemen"
        )
        if conn.is_connected():
            return conn
    except Error as e:
        messagebox.showerror("Error", f"Gagal connect ke MySQL: {str(e)}")
        return None

# ================= BUAT DATABASE =================
def buat_database():
    conn_server = None
    try:
        conn_server = mysql.connector.connect(host="localhost", user="root", password="")
        cur = conn_server.cursor()
        cur.execute("CREATE DATABASE IF NOT EXISTS dbapartemen")
        conn_server.commit()
    except Error as e:
        messagebox.showerror("Error", f"Gagal membuat database: {str(e)}")
    finally:
        if conn_server and conn_server.is_connected():
            cur.close()
            conn_server.close()

# ================= BUAT TABEL =================
def buat_tabel():
    db = koneksi()
    if not db:
        return
    try:
        cur = db.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS tblPelanggan(
                idpelanggan VARCHAR(10) PRIMARY KEY,
                nama VARCHAR(50) NOT NULL,
                nohp VARCHAR(20) NOT NULL,
                email VARCHAR(100) NOT NULL
            )
        """)
        db.commit()
    except Error as e:
        messagebox.showerror("Error", f"Gagal membuat tabel: {str(e)}")
    finally:
        cur.close()
        db.close()

# ================= TAMPIL DATA =================
def tampil_data():
    for i in tree.get_children():
        tree.delete(i)

    db = koneksi()
    if not db:
        return
    try:
        cur = db.cursor()
        cur.execute("SELECT * FROM tblPelanggan")
        for row in cur.fetchall():
            tree.insert("", END, values=row)
    except Error as e:
        messagebox.showerror("Error", f"Gagal menampilkan data: {str(e)}")
    finally:
        cur.close()
        db.close()

# ================= TAMBAH DATA =================
def tambah_data():
    if var_idpelanggan.get() == "" or var_nama.get() == "" or var_nohp.get() == "" or var_email.get() == "":
        messagebox.showwarning("Peringatan", "Semua kolom harus diisi")
        return

    db = koneksi()
    if not db:
        return
    try:
        cur = db.cursor()
        cur.execute("INSERT INTO tblPelanggan VALUES (%s,%s,%s,%s)",
                    (var_idpelanggan.get(), var_nama.get(), var_nohp.get(), var_email.get()))
        db.commit()
        tampil_data()
        clear()
        messagebox.showinfo("Sukses", "Data berhasil ditambahkan")
    except Error as e:
        messagebox.showerror("Error", f"Gagal menambahkan data: {str(e)}")
    finally:
        cur.close()
        db.close()

# ================= HAPUS DATA =================
def hapus_data():
    if var_idpelanggan.get() == "":
        messagebox.showwarning("Peringatan", "Pilih data yang akan dihapus!")
        return

    db = koneksi()
    if not db:
        return
    try:
        cur = db.cursor()
        cur.execute("DELETE FROM tblPelanggan WHERE idpelanggan=%s", (var_idpelanggan.get(),))
        db.commit()
        tampil_data()
        clear()
        messagebox.showinfo("Sukses", "Data berhasil dihapus!")
    except Error as e:
        messagebox.showerror("Error", f"Gagal menghapus data: {str(e)}")
    finally:
        cur.close()
        db.close()

# ================= UBAH DATA =================
def ubah_data():
    if var_idpelanggan.get() == "":
        messagebox.showwarning("Peringatan", "Pilih data yang akan diubah!")
        return

    db = koneksi()
    if not db:
        return
    try:
        cur = db.cursor()
        cur.execute("""
            UPDATE tblPelanggan SET nama=%s, nohp=%s, email=%s WHERE idpelanggan=%s
        """, (var_nama.get(), var_nohp.get(), var_email.get(), var_idpelanggan.get()))
        db.commit()
        tampil_data()
        clear()
        messagebox.showinfo("Sukses", "Data berhasil diubah!")
    except Error as e:
        messagebox.showerror("Error", f"Gagal mengubah data: {str(e)}")
    finally:
        cur.close()
        db.close()

# ================= PILIH ITEM =================
def pilih_item(event):
    selected = tree.focus()
    if not selected:
        return
    data = tree.item(selected)["values"]
    var_idpelanggan.set(data[0])
    var_nama.set(data[1])
    var_nohp.set(data[2])
    var_email.set(data[3])

# ================= CLEAR FORM =================
def clear():
    var_idpelanggan.set("")
    var_nama.set("")
    var_nohp.set("")
    var_email.set("")

# ================= KELUAR =================
def pelanggan_keluar():
    root.destroy()

# ================= REFRESH =================
def refresh():
    tampil_data()
    messagebox.showinfo("Info", "Data berhasil di-refresh")

# ================= MAIN =================
buat_database()
buat_tabel()

root = Tk()
root.title("DATABASE PELANGGAN")
root.geometry("600x600")
root.resizable(False, False)

top_frame = tk.Frame(root, bg="#a9a9a9", height=60)
top_frame.pack(fill="x")
label = tk.Label(top_frame, text="PELANGGAN", font=("Arial", 11, "bold"), bg="#a9a9a9", fg="white")
label.pack(pady=10)

# ================= Frame Input =================
frame_input = LabelFrame(root, text="DATA PELANGGAN", padx=10, pady=10)
frame_input.pack(fill=X, expand=True, padx=10, pady=10)

Label(frame_input, text="Id Pelanggan :").grid(row=0, column=0, sticky=W)
Label(frame_input, text="Nama :").grid(row=1, column=0, sticky=W)
Label(frame_input, text="No HP :").grid(row=2, column=0, sticky=W)
Label(frame_input, text="Email :").grid(row=3, column=0, sticky=W)

var_idpelanggan = StringVar()
var_nama = StringVar()
var_nohp = StringVar()
var_email = StringVar()

Entry(frame_input, textvariable=var_idpelanggan, width=30).grid(row=0, column=1, pady=5)
Entry(frame_input, textvariable=var_nama, width=30).grid(row=1, column=1, pady=5)
Entry(frame_input, textvariable=var_nohp, width=30).grid(row=2, column=1, pady=5)
Entry(frame_input, textvariable=var_email, width=30).grid(row=3, column=1, pady=5)

# ================= Tombol =================
frame_tombol = Frame(root, pady=10)
frame_tombol.pack()
Button(frame_tombol, text="TAMBAH", width=10, command=tambah_data).grid(row=0, column=0, padx=5)
Button(frame_tombol, text="UBAH", width=10, command=ubah_data).grid(row=0, column=1, padx=5)
Button(frame_tombol, text="HAPUS", width=10, command=hapus_data).grid(row=0, column=2, padx=5)
Button(frame_tombol, text="CLEAR", width=10, command=clear).grid(row=0, column=3, padx=5)
Button(frame_tombol, text="REFRESH", width=10, fg="blue", command=refresh).grid(row=0, column=4, padx=5)
Button(frame_tombol, text="KELUAR", width=10, fg="red", command=pelanggan_keluar).grid(row=0, column=5, padx=5)

# ================= Treeview =================
frame_tabel = Frame(root)
frame_tabel.pack(fill=BOTH, expand=True, padx=10, pady=10)

columns = ("Id Pelanggan", "Nama", "No HP", "Email")
tree = ttk.Treeview(frame_tabel, columns=columns, show="headings")

# Scrollbar vertikal
scroll_y = Scrollbar(frame_tabel, orient=VERTICAL, command=tree.yview)
scroll_y.pack(side=RIGHT, fill=Y)
tree.configure(yscrollcommand=scroll_y.set)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=120)

tree.pack(fill=BOTH, expand=True)
tree.bind("<ButtonRelease-1>", pilih_item)

# ================= Load awal =================
tampil_data()
root.mainloop()
