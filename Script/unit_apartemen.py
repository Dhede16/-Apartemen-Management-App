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
            print("Berhasil connect ke MySQL!!")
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
        print("Database dibuat / sudah ada")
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
        sql = """
        CREATE TABLE IF NOT EXISTS tblunitapartemen(
            idunit VARCHAR(10) PRIMARY KEY,
            tipe VARCHAR(50) NOT NULL,
            lantai VARCHAR(200) NOT NULL,
            harga_per_bulan DECIMAL(10, 2) NOT NULL,
            status VARCHAR(20) NOT NULL
        )
        """
        cur.execute(sql)
        db.commit()
        print("Tabel dibuat / sudah ada")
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
        cur.execute("SELECT * FROM tblunitapartemen")
        for row in cur.fetchall():
            tree.insert("", END, values=row)
    except Error as e:
        messagebox.showerror("Error", f"Gagal menampilkan data: {str(e)}")
    finally:
        cur.close()
        db.close()

# ================= TAMBAH DATA =================
def tambah_data():
    if var_idunit.get() == "" or var_tipe.get() == "" or var_lantai.get() == "" or var_harga_per_bulan.get() == "" or var_status.get() == "":
        messagebox.showwarning("Peringatan", "Semua kolom harus diisi")
        return

    db = koneksi()
    if not db:
        return
    try:
        cur = db.cursor()
        cur.execute("INSERT INTO tblunitapartemen VALUES (%s,%s,%s,%s,%s)",
                    (var_idunit.get(), var_tipe.get(), var_lantai.get(), var_harga_per_bulan.get(), var_status.get()))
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
    if var_idunit.get() == "":
        messagebox.showwarning("Peringatan", "Pilih data yang akan dihapus!")
        return

    db = koneksi()
    if not db:
        return
    try:
        cur = db.cursor()
        cur.execute("DELETE FROM tblunitapartemen WHERE idunit = %s", (var_idunit.get(),))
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
    if var_idunit.get() == "":
        messagebox.showwarning("Peringatan", "Pilih data yang akan diubah!")
        return

    db = koneksi()
    if not db:
        return
    try:
        cur = db.cursor()
        cur.execute("""
        UPDATE tblunitapartemen 
        SET tipe=%s, lantai=%s, harga_per_bulan=%s, status=%s 
        WHERE idunit=%s
        """, (var_tipe.get(), var_lantai.get(), var_harga_per_bulan.get(), var_status.get(), var_idunit.get()))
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
    var_idunit.set(data[0])
    var_tipe.set(data[1])
    var_lantai.set(data[2])
    var_harga_per_bulan.set(data[3])
    var_status.set(data[4])

# ================= CLEAR FORM =================
def clear():
    var_idunit.set("")
    var_tipe.set("")
    var_lantai.set("")
    var_harga_per_bulan.set("")
    var_status.set("")

# ================= KELUAR =================
def unitapartemen_keluar():
    root.destroy()

# ================= REFRESH =================
def refresh():
    tampil_data()
    messagebox.showinfo("Info", "Data berhasil di-refresh")

# ================= MAIN =================
buat_database()
buat_tabel()

root = Tk()
root.title("DATABASE UNIT APARTEMEN")
root.geometry("1000x600")
root.resizable(False, False)

top_frame = tk.Frame(root, bg="#a9a9a9", height=60)
top_frame.pack(fill="x")
label = tk.Label(top_frame, text="UNIT APARTEMEN", font=("Arial", 11, "bold"), bg="#a9a9a9", fg="white")
label.pack(pady=10)

# ================= Frame Input =================
frame_input = LabelFrame(root, text="DATA UNIT APARTEMEN", padx=10, pady=10)
frame_input.pack(fill=X, expand=True, padx=10, pady=10)

Label(frame_input, text="Id Unit : ").grid(row=0, column=0, sticky=W)
Label(frame_input, text="Tipe : ").grid(row=1, column=0, sticky=W)
Label(frame_input, text="Lantai : ").grid(row=2, column=0, sticky=W)
Label(frame_input, text="Harga Per Bulan : Rp").grid(row=3, column=0, sticky=W)
Label(frame_input, text="Status : ").grid(row=4, column=0, sticky=W)

var_idunit = StringVar()
var_tipe = StringVar()
var_lantai = StringVar()
var_harga_per_bulan = StringVar()
var_status = StringVar()

Entry(frame_input, textvariable=var_idunit, width=30).grid(row=0, column=1, pady=5)
combo_tipe = ttk.Combobox(frame_input, values=("1 Bedroom", "2 Bedroom", "3 Bedroom", "Penthouse"), textvariable=var_tipe, width=30, state="readonly")
combo_tipe.grid(row=1, column=1, pady=5)
Entry(frame_input, textvariable=var_lantai, width=30).grid(row=2, column=1, pady=5)
Entry(frame_input, textvariable=var_harga_per_bulan, width=30).grid(row=3, column=1, pady=5)
ttk.Combobox(frame_input, values=("Tersedia", "Tidak Tersedia"), state="readonly", textvariable=var_status, width=30).grid(row=4, column=1, pady=5)

# ================= Tombol =================
frame_tombol = Frame(root, pady=10)
frame_tombol.pack()
Button(frame_tombol, text="TAMBAH", width=10, command=tambah_data).grid(row=0, column=0, padx=5)
Button(frame_tombol, text="UBAH", width=10, command=ubah_data).grid(row=0, column=1, padx=5)
Button(frame_tombol, text="HAPUS", width=10, command=hapus_data).grid(row=0, column=2, padx=5)
Button(frame_tombol, text="CLEAR", width=10, command=clear).grid(row=0, column=3, padx=5)
Button(frame_tombol, text="REFRESH", width=10, fg="blue", command=refresh).grid(row=0, column=4, padx=5)
Button(frame_tombol, text="KELUAR", width=10, fg="red", command=unitapartemen_keluar).grid(row=0, column=5, padx=5)

# ================= Treeview =================
frame_tabel = Frame(root)
frame_tabel.pack(fill=BOTH, expand=True, padx=10, pady=10)

columns = ("Id Unit", "Tipe", "Lantai", "Harga/Bulan", "Status")
tree = ttk.Treeview(frame_tabel, columns=columns, show="headings")

# Scrollbar vertikal & horizontal
scroll_y = Scrollbar(frame_tabel, orient=VERTICAL, command=tree.yview)
scroll_y.pack(side=RIGHT, fill=Y)
tree.configure(yscrollcommand=scroll_y.set)

scroll_x = Scrollbar(frame_tabel, orient=HORIZONTAL, command=tree.xview)
scroll_x.pack(side=BOTTOM, fill=X)
tree.configure(xscrollcommand=scroll_x.set)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150)
tree.pack(fill=BOTH, expand=True)
tree.bind("<ButtonRelease-1>", pilih_item)

# ================= Load awal =================
tampil_data()
root.mainloop()
