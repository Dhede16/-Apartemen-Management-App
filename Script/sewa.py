import mysql.connector
from tkinter import *
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import tkinter as tk
from mysql.connector import Error
import math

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
        messagebox.showerror("Error", f"Gagal connect ke MySQL : {str(e)}")
        return None

# ================= BUAT DATABASE =================
def buat_database():
    try:
        conn_server = mysql.connector.connect(host="localhost", user="root", password="")
        cur = conn_server.cursor()
        cur.execute("CREATE DATABASE IF NOT EXISTS dbapartemen")
        conn_server.commit()
    except Error as e:
        messagebox.showerror("Error", f"Gagal membuat database : {str(e)}")
    finally:
        if conn_server.is_connected():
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
            CREATE TABLE IF NOT EXISTS tblsewa(
                idsewa VARCHAR(10) PRIMARY KEY,
                idpelanggan VARCHAR(50) NOT NULL,
                idunit VARCHAR(200) NOT NULL,
                tanggal_mulai DATE NOT NULL,
                tanggal_selesai DATE NOT NULL,
                total_bayar DECIMAL(10, 2) NOT NULL,
                status_pembayaran VARCHAR(20) NOT NULL
            )
        """)
        db.commit()
    except Error as e:
        messagebox.showerror("Error", f"Gagal membuat tabel: {str(e)}")
    finally:
        cur.close()
        db.close()

# ================= AUTO GENERATE ID SEWA =================
def generate_idsewa():
    db = koneksi()
    if not db:
        return "S001"
    try:
        cur = db.cursor()
        cur.execute("SELECT idsewa FROM tblsewa ORDER BY idsewa DESC LIMIT 1")
        last = cur.fetchone()
        if last:
            return f"S{int(last[0][1:]) + 1:03d}"
        else:
            return "S001"
    except Error:
        return "S001"
    finally:
        cur.close()
        db.close()

# ================= HITUNG TOTAL BAYAR =================
def hitung_total():
    try:
        start = tanggal_mulai.get_date()
        end = tanggal_selesai.get_date()
        if end < start:
            messagebox.showwarning("Tanggal Salah", "Tanggal selesai tidak boleh lebih kecil dari tanggal mulai!")
            var_total_bayar.set("")
            return

        selisih_hari = (end - start).days
        bulan = math.ceil(selisih_hari / 30)  # Dibulatkan ke atas

        db = koneksi()
        if not db:
            var_total_bayar.set("")
            return

        cur = db.cursor()
        cur.execute("SELECT harga_per_bulan FROM tblunitapartemen WHERE idunit=%s", (var_idunit.get(),))
        harga = cur.fetchone()
        if harga:
            total = float(harga[0]) * bulan
            var_total_bayar.set(f"{total:.2f}")
        else:
            var_total_bayar.set("")
    except Error as e:
        messagebox.showerror("Error", f"Terjadi kesalahan: {str(e)}")
    finally:
        if 'cur' in locals():
            cur.close()
        if 'db' in locals() and db.is_connected():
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
        cur.execute("SELECT * FROM tblsewa")
        for row in cur.fetchall():
            tree.insert("", END, values=row)
    except Error as e:
        messagebox.showerror("Error", f"Gagal menampilkan data: {str(e)}")
    finally:
        cur.close()
        db.close()

# ================= TAMBAH DATA =================
def tambah_data():
    if var_idpelanggan.get() == "" or var_idunit.get() == "" or var_total_bayar.get() == "" or var_status.get() == "":
        messagebox.showwarning("Peringatan", "Semua kolom harus diisi!")
        return

    var_idsewa.set(generate_idsewa())
    db = koneksi()
    if not db:
        return
    try:
        cur = db.cursor()
        sql = "INSERT INTO tblsewa VALUES (%s,%s,%s,%s,%s,%s,%s)"
        data = (
            var_idsewa.get(), var_idpelanggan.get(), var_idunit.get(),
            tanggal_mulai.get(), tanggal_selesai.get(), var_total_bayar.get(), var_status.get()
        )
        cur.execute(sql, data)
        cur.execute("UPDATE tblunitapartemen SET status='Tidak Tersedia' WHERE idunit=%s", (var_idunit.get(),))
        db.commit()
        messagebox.showinfo("Sukses", "Data berhasil ditambahkan!")
        tampil_data()
        clear()
    except Error as e:
        messagebox.showerror("Error", f"Gagal menambahkan data: {str(e)}")
    finally:
        cur.close()
        db.close()

# ================= HAPUS DATA =================
def hapus_data():
    if var_idsewa.get() == "":
        messagebox.showwarning("Peringatan", "Pilih data yang akan dihapus!")
        return

    db = koneksi()
    if not db:
        return
    try:
        cur = db.cursor()
        cur.execute("SELECT idunit FROM tblsewa WHERE idsewa=%s", (var_idsewa.get(),))
        unit = cur.fetchone()
        if unit:
            cur.execute("UPDATE tblunitapartemen SET status='Tersedia' WHERE idunit=%s", (unit[0],))
        cur.execute("DELETE FROM tblsewa WHERE idsewa=%s", (var_idsewa.get(),))
        db.commit()
        messagebox.showinfo("Sukses", "Data berhasil dihapus!")
        tampil_data()
        clear()
    except Error as e:
        messagebox.showerror("Error", f"Gagal menghapus data: {str(e)}")
    finally:
        cur.close()
        db.close()

# ================= UBAH DATA =================
def ubah_data():
    if var_idsewa.get() == "":
        messagebox.showwarning("Peringatan", "Pilih data yang akan diubah!")
        return

    db = koneksi()
    if not db:
        return
    try:
        cur = db.cursor()
        cur.execute("SELECT idunit FROM tblsewa WHERE idsewa=%s", (var_idsewa.get(),))
        lama = cur.fetchone()
        idunit_lama = lama[0] if lama else None

        cur.execute("""
        UPDATE tblsewa SET idpelanggan=%s, idunit=%s, tanggal_mulai=%s, tanggal_selesai=%s, total_bayar=%s, status_pembayaran=%s
        WHERE idsewa=%s
        """, (var_idpelanggan.get(), var_idunit.get(), tanggal_mulai.get(), tanggal_selesai.get(), var_total_bayar.get(), var_status.get(), var_idsewa.get()))

        if idunit_lama and idunit_lama != var_idunit.get():
            cur.execute("UPDATE tblunitapartemen SET status='Tersedia' WHERE idunit=%s", (idunit_lama,))
        cur.execute("UPDATE tblunitapartemen SET status='Tidak Tersedia' WHERE idunit=%s", (var_idunit.get(),))
        db.commit()
        messagebox.showinfo("Sukses", "Data berhasil diubah!")
        tampil_data()
        clear()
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
    var_idsewa.set(data[0])
    var_idpelanggan.set(data[1])
    var_idunit.set(data[2])
    tanggal_mulai.set_date(data[3])
    tanggal_selesai.set_date(data[4])
    var_total_bayar.set(data[5])
    var_status.set(data[6])

# ================= CLEAR FORM =================
def clear():
    var_idsewa.set("")
    var_idpelanggan.set("")
    var_idunit.set("")
    var_total_bayar.set("")
    var_status.set("")
    load_combobox()

# ================= LOAD COMBOBOX =================
def load_combobox():
    db = koneksi()
    if not db:
        return
    try:
        cur = db.cursor()
        cur.execute("SELECT idpelanggan FROM tblpelanggan")
        combo_idpelanggan['values'] = [row[0] for row in cur.fetchall()]

        cur.execute("SELECT idunit FROM tblunitapartemen WHERE status='Tersedia'")
        combo_idunit['values'] = [row[0] for row in cur.fetchall()]
    except Error as e:
        messagebox.showerror("Error", f"Gagal load combobox: {str(e)}")
    finally:
        cur.close()
        db.close()

# ================= SEWA KELUAR =================
def sewa_keluar():
    root.destroy()

# ================= REFRESH =================
def refresh():
    load_combobox()
    tampil_data()
    messagebox.showinfo("Info", "Data berhasil di-refresh")

# ================= GUI =================
buat_database()
buat_tabel()

root = Tk()
root.title("DATABASE SEWA")
root.geometry("1000x600")
root.resizable(False, False)

top_frame = tk.Frame(root, bg="#a9a9a9", height=60)
top_frame.pack(fill="x")
label = tk.Label(top_frame, text="SEWA", font=("Arial", 11, "bold"), bg="#a9a9a9", fg="white")
label.pack(pady=10)

# Variabel
var_idsewa = StringVar()
var_idpelanggan = StringVar()
var_idunit = StringVar()
var_total_bayar = StringVar()
var_status = StringVar()

# Frame Input
frame_input = LabelFrame(root, text="DATA SEWA", padx=10, pady=10)
frame_input.pack(fill=X, padx=10, pady=10)

Label(frame_input, text="Id Sewa :").grid(row=0, column=0, sticky=W)
Label(frame_input, text="Id Pelanggan :").grid(row=1, column=0, sticky=W)
Label(frame_input, text="Id Unit :").grid(row=2, column=0, sticky=W)
Label(frame_input, text="Tanggal Mulai :").grid(row=3, column=0, sticky=W)
Label(frame_input, text="Tanggal Selesai :").grid(row=4, column=0, sticky=W)
Label(frame_input, text="Total Bayar : Rp").grid(row=5, column=0, sticky=W)
Label(frame_input, text="Status Pembayaran :").grid(row=6, column=0, sticky=W)

Entry(frame_input, textvariable=var_idsewa, width=30).grid(row=0, column=1, pady=5)
combo_idpelanggan = ttk.Combobox(frame_input, textvariable=var_idpelanggan, width=30, state="readonly")
combo_idpelanggan.grid(row=1, column=1, pady=5)
combo_idunit = ttk.Combobox(frame_input, textvariable=var_idunit, width=30, state="readonly")
combo_idunit.grid(row=2, column=1, pady=5)

tanggal_mulai = DateEntry(frame_input, width=30, date_pattern='yyyy-mm-dd')
tanggal_mulai.grid(row=3, column=1, pady=5)
tanggal_selesai = DateEntry(frame_input, width=30, date_pattern='yyyy-mm-dd')
tanggal_selesai.grid(row=4, column=1, pady=5)

Entry(frame_input, textvariable=var_total_bayar, width=30, state="readonly").grid(row=5, column=1, pady=5)
combo_status = ttk.Combobox(frame_input, values=("Lunas", "Belum Lunas"), textvariable=var_status, width=30, state="readonly")
combo_status.grid(row=6, column=1, pady=5)

# Bind otomatis hitung total bayar
tanggal_mulai.bind("<<DateEntrySelected>>", lambda e: hitung_total())
tanggal_selesai.bind("<<DateEntrySelected>>", lambda e: hitung_total())
combo_idunit.bind("<<ComboboxSelected>>", lambda e: hitung_total())

# Tombol
frame_tombol = Frame(root, pady=10)
frame_tombol.pack()
Button(frame_tombol, text="TAMBAH", width=10, command=tambah_data).grid(row=0, column=0, padx=5)
Button(frame_tombol, text="UBAH", width=10, command=ubah_data).grid(row=0, column=1, padx=5)
Button(frame_tombol, text="HAPUS", width=10, command=hapus_data).grid(row=0, column=2, padx=5)
Button(frame_tombol, text="CLEAR", width=10, command=clear).grid(row=0, column=3, padx=5)
Button(frame_tombol, text="REFRESH", width=10, fg="blue", command=refresh).grid(row=0, column=4, padx=5)
Button(frame_tombol, text="KELUAR", width=10, fg="red", command=sewa_keluar).grid(row=0, column=5, padx=5)

# Tabel
frame_tabel = Frame(root)
frame_tabel.pack(fill=BOTH, expand=True, padx=10, pady=10)
columns = ("Id Sewa", "Id Pelanggan", "Id Unit", "Tanggal Mulai", "Tanggal Selesai", "Total Bayar", "Status Pembayaran")
tree = ttk.Treeview(frame_tabel, columns=columns, show="headings")

# Scrollbar
scroll_y = Scrollbar(frame_tabel, orient=VERTICAL, command=tree.yview)
scroll_y.pack(side=RIGHT, fill=Y)
tree.configure(yscrollcommand=scroll_y.set)

scroll_x = Scrollbar(frame_tabel, orient=HORIZONTAL, command=tree.xview)
scroll_x.pack(side=BOTTOM, fill=X)
tree.configure(xscrollcommand=scroll_x.set)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=130)
tree.pack(fill=BOTH, expand=True)
tree.bind("<<TreeviewSelect>>", pilih_item)

# Load combobox dan tampil data awal
load_combobox()
tampil_data()

root.mainloop()
