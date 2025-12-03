import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk

# DATA MODEL (OOP)
class MataKuliah:
    def __init__(self, nama, sks, dosen):
        self.nama = nama                    # enkapsulasi
        self.sks = sks
        self.dosen = dosen

class Jadwal:
    def __init__(self, hari, mulai, selesai, kelas):
        self.hari = hari
        self.mulai = mulai
        self.selesai = selesai
        self.kelas = kelas

    def bentrok(self, other):
        if self.hari != other.hari:
            return False
        s1 = int(self.mulai.replace(".", ""))
        e1 = int(self.selesai.replace(".", ""))
        s2 = int(other.mulai.replace(".", ""))
        e2 = int(other.selesai.replace(".", ""))
        return not (e1 <= s2 or e2 <= s1)

class KRS:
    def __init__(self):
        self.data = []  # (matkul, Jadwal)

    def total_sks(self):
        return sum(mk.sks for mk, _ in self.data)

    def count(self):
        return len(self.data)

    def exists(self, nama):
        return any(mk.nama == nama for mk, _ in self.data)

    def tambah(self, mk, jd):
        if self.exists(mk.nama):
            return "Mata kuliah sudah dipilih."

        for _, j in self.data:
            if jd.bentrok(j):
                return f"Jadwal bentrok dengan {j.hari} {j.mulai}-{j.selesai}"

        if self.total_sks() + mk.sks > 20:
            return "Total SKS melebihi 20."

        if self.count() >= 10:
            return "Mata kuliah sudah mencapai 10."

        self.data.append((mk, jd))
        return "OK"

    def hapus(self, index):
        del self.data[index]

# DATA DOSEN
dosen_data = {
    "Pendidikan Agama Islam": "Mas'ut S.Ag., M.SI.",
    "Pendidikan Agama Kristen": "Drs. Pdt. Victor Imanuel Latuputty M.Th.",
    "Pendidikan Agama Katolik": "Johanes Wahyu Tris Murdani S.S., M.Fil.",
    "Rangkaian Listrik": "Agung Budi Prasetijo S.T., M.I.T., Ph.D.",
    "Bahasa Inggris I": "Patricia Evericho Mountaines S.T., M.Cs.",
    "Teknologi Informasi": "Bellia Dwi Cahya Putri, S.T., M.T.;Dr. Delphi Hanggoro S.T., M.T.",
    "Kalkulus 1": "Bambang Irawanto S.Si., M.Si.;Jovian Dian Pratama S.Mat., M.Mat.;Kuntoro Adi Nugroho S.T., M.Eng., Ph.D.",
    "Fisika Dasar 1": "Dr.Eng. Udi Harmoko S.Si., M.Si.;Zaenul Muhlisin S.Si., M.Si., F.Med.;Arseto S. Nugroho S.T., M.Eng.",
    "Pemrograman Dasar": "Rinta Kridalukmana S.Kom., M.T., Ph.D.;Ilmam Fauzi Hashbil Alim S.T., M.Kom.",
    "Praktikum Pemrograman Dasar": "Rinta Kridalukmana S.Kom., M.T., Ph.D.;Ilmam Fauzi Hashbil Alim S.T., M.Kom.",
    "Olahraga": "Dr. Dra. Niken Fatimah Nurhayati M.Pd.",
    "Kimia": "Nor Basid Adiwibawa Prasetya S.Si., M.Sc., Ph.D;Alvin Romadhoni Putra Hidayat S.Si., M.Si.",
}

# DATA JADWAL
jadwal_data = {
    "Pendidikan Agama Islam": (2, [
        ("Senin", "07.00", "08.40", "A"),
        ("Rabu", "16.10", "17.50", "B"),
        ("Senin", "08.45", "10.25", "C"),
    ]),
    "Pendidikan Agama Kristen": (2, [
        ("Kamis", "18.00", "19.40", "A"),
    ]),
    "Pendidikan Agama Katolik": (2, [
        ("Rabu", "18.15", "19.55", "A"),
    ]),
    "Rangkaian Listrik": (2, [
        ("Senin", "10.40", "12.20", "A"),
        ("Senin", "13.00", "14.40", "B"),
        ("Selasa", "07.00", "08.40", "C"),
        ("Rabu", "07.00", "08.40", "D"),
    ]),
    "Bahasa Inggris I": (1, [
        ("Kamis", "14.30", "15.20", "A"),
        ("Selasa", "12.30", "13.20", "B"),
        ("Selasa", "11.30", "12.20", "C"),
        ("Selasa", "13.30", "14.20", "D"),
    ]),
    "Teknologi Informasi": (3, [
        ("Senin", "13.00", "15.30", "A"),
        ("Jumat", "08.50", "11.20", "B"),
        ("Rabu", "08.50", "11.20", "C"),
        ("Rabu", "11.30", "14.00", "D"),
    ]),
    "Kalkulus 1": (3, [
        ("Kamis", "07.00", "09.30", "A"),
        ("Kamis", "09.40", "12.10", "B"),
        ("Jumat", "14.00", "16.30", "C"),
        ("Jumat", "07.00", "09.30", "D"),
    ]),
    "Fisika Dasar 1": (3, [
        ("Jumat", "07.00", "09.30", "A"),
        ("Jumat", "13.00", "15.30", "B"),
        ("Kamis", "07.00", "09.30", "C"),
        ("Kamis", "09.40", "12.10", "D"),
    ]),
    "Pemrograman Dasar": (2, [
        ("Selasa", "15.10", "16.50", "A"),
        ("Selasa", "10.40", "12.20", "B"),
        ("Senin", "07.00", "08.40", "C"),
        ("Senin", "14.50", "16.30", "D"),
    ]),
    "Praktikum Pemrograman Dasar": (1, [
        ("Sabtu", "08.00", "08.50", "A"),
        ("Sabtu", "09.00", "09.50", "B"),
        ("Sabtu", "10.00", "10.50", "C"),
        ("Sabtu", "11.00", "11.50", "D"),
    ]),
    "Olahraga": (1, [
        ("Selasa", "08.30", "09.20", "A"),
        ("Selasa", "06.00", "06.50", "B"),
        ("Selasa", "09.30", "10.20", "C"),
        ("Senin", "06.00", "06.50", "D"),
    ]),
    "Kimia": (2, [
        ("Kamis", "16.00", "17.40", "A"),
        ("Kamis", "07.00", "08.40", "B"),
        ("Kamis", "14.10", "15.50", "C"),
        ("Jumat", "13.00", "14.40", "D"),
    ]),
}

# GUI
class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Penjadwalan Mata Kuliah - KRS")
        self.krs = KRS()

        # Kunci KRS setelah konfirmasi
        self.krs_locked = False  

        self.load_background()
        self.root.bind("<Configure>", self.resize_bg)
        self.show_login()

    # BACKGROUND
    def load_background(self):
        self.img_raw = Image.open("muladi-dome-website.jpg")
        self.bg = ImageTk.PhotoImage(self.img_raw)

        self.canvas = tk.Canvas(self.root, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.bg_id = self.canvas.create_image(0, 0, image=self.bg, anchor="nw")

    def resize_bg(self, event=None):
        w = self.root.winfo_width()
        h = self.root.winfo_height()

        # avoid zero-size during init
        if w < 10 or h < 10:
            return
        resized = self.img_raw.resize((w, h))
        self.bg = ImageTk.PhotoImage(resized)
        self.canvas.itemconfig(self.bg_id, image=self.bg)

    # LOGIN SCREEN
    def show_login(self):
        self.card = tk.Frame(self.canvas, bg="white")
        self.card.place(relx=0.5, rely=0.5, anchor="center", width=430, height=250)

        # header
        header = tk.Frame(self.canvas, bg="#1E3A8A")
        header.place(relx=0, rely=0, relwidth=1, height=80)
        tk.Label(header, text="PENJADWALAN MATA KULIAH",
                 bg="#1E3A8A", fg="white",
                 font=("Segoe UI", 20, "bold")).pack(pady=20)

        tk.Label(self.card, text="Login Mahasiswa",
                 font=("Segoe UI", 18, "bold"), bg="white").pack(pady=10)

        tk.Label(self.card, text="Nama", bg="white").pack()
        self.nama_entry = tk.Entry(self.card, font=("Segoe UI", 12))
        self.nama_entry.pack(pady=5)

        tk.Label(self.card, text="NIM", bg="white").pack()
        self.nim_entry = tk.Entry(self.card, font=("Segoe UI", 12))
        self.nim_entry.pack(pady=5)

        tk.Button(self.card, text="Masuk",
                  font=("Segoe UI", 12, "bold"),
                  bg="#1E3A8A", fg="white",
                  command=self.open_krs).pack(pady=10)

    # HALAMAN KRS
    def open_krs(self):
        nama = self.nama_entry.get().strip()
        nim = self.nim_entry.get().strip()

        # cek kosong
        if not nama or not nim:
            messagebox.showerror("Error", "Nama & NIM wajib diisi.")
            return

        # Validasi nama hanya huruf
        if not nama.replace(" ", "").isalpha():
            messagebox.showerror("Error", "Nama hanya boleh berisi huruf dan spasi.")
            return

        # NIM harus angka
        if not nim.isdigit():
            messagebox.showerror("Error", "NIM tidak valid!")
            return

        # ambil nama dan NIM
        student_name = nama
        student_nim = nim

        self.card.destroy()

        # header
        header = tk.Frame(self.canvas, bg="#1E3A8A")
        header.place(relx=0, rely=0, relwidth=1, height=80)
        tk.Label(header, text="PENJADWALAN MATA KULIAH",
                 bg="#1E3A8A", fg="white",
                 font=("Segoe UI", 20, "bold")).pack(pady=20)

        # PANEL KIRI
        left = tk.Frame(self.canvas, bg="white")
        left.place(relx=0.02, rely=0.15, relwidth=0.35, relheight=0.75)
        tk.Label(left, text="Pilih Mata Kuliah",
                 bg="white", font=("Segoe UI", 14, "bold")).pack(pady=10)

        self.cb_mk = ttk.Combobox(left, font=("Segoe UI", 12),
                                  values=list(jadwal_data.keys()))
        self.cb_mk.pack(fill="x", padx=20)
        self.cb_mk.bind("<<ComboboxSelected>>", self.update_jadwal)

        tk.Label(left, text="Pilih Kelas & Jadwal",
                 bg="white", font=("Segoe UI", 13)).pack(pady=10)

        self.cb_jadwal = ttk.Combobox(left, font=("Segoe UI", 12))
        self.cb_jadwal.pack(fill="x", padx=20)

        tk.Button(left, text="Pilih Kelas",
                  bg="green", fg="white",
                  font=("Segoe UI", 12, "bold"),
                  command=self.tambah).pack(pady=25)

        # PANEL KANAN
        right = tk.Frame(self.canvas, bg="white")
        right.place(relx=0.40, rely=0.15, relwidth=0.58, relheight=0.75)

        tk.Label(right, text="KARTU RENCANA STUDI",
                 bg="white", font=("Segoe UI", 14, "bold")).pack(pady=6)

        # ADDED: student info frame placed above table (prevents overlap)
        info_frame = tk.Frame(right, bg="white")
        info_frame.pack(pady=(0, 6), anchor="w", padx=10)
        tk.Label(info_frame, text=f"Nama: {student_name}", bg="white").pack(anchor="w")
        tk.Label(info_frame, text=f"NIM : {student_nim}", bg="white").pack(anchor="w")

        style = ttk.Style()
        style.configure("Treeview", rowheight=45)

        # tabel
        self.table = ttk.Treeview(
            right,
            columns=("No", "Mata Kuliah", "SKS", "Kelas", "Jadwal", "Dosen", "Hapus"),
            show="headings",
            height=10
        )
        self.table.pack(fill="both", padx=20)

        widths = {
            "No": 30, "Mata Kuliah": 180, "SKS": 30, "Kelas": 50,
            "Jadwal": 120, "Dosen": 250, "Hapus": 40
        }

        for col in self.table["columns"]:
            self.table.heading(col, text=col)
            self.table.column(col, width=widths[col], anchor="center")

        # EVENT DELETE
        self.table.bind("<Button-1>", self.delete_row)

        # TOMBOL KONFIRMASI DAN EDIT
        # TOMBOL EDIT (default: terkunci)
        self.btn_edit = tk.Button(self.canvas,
                                  text="Edit KRS",
                                  bg="orange",
                                  fg="white",
                                  font=("Segoe UI", 14, "bold"),
                                  state="disabled",
                                  command=self.unlock_krs)
        self.btn_edit.place(relx=0.62, rely=0.92, width=200, height=50)

        # TOMBOL KONFIRMASI
        tk.Button(self.canvas,
                  text="Konfirmasi KRS",
                  bg="#2563EB", fg="white",
                  font=("Segoe UI", 14, "bold"),
                  command=self.konfirmasi)\
            .place(relx=0.40, rely=0.92, width=200, height=50)

    # FUNGSI UPDATE JADWAL
    def update_jadwal(self, e=None):
        mk = self.cb_mk.get()
        if mk:
            sks, jd_list = jadwal_data[mk]
            hasil = [f"{j[3]} - {j[0]} {j[1]}-{j[2]}" for j in jd_list]
            self.cb_jadwal["values"] = hasil

    # FUNGSI TAMBAH MATA KULIAH
    def tambah(self):
        if self.krs_locked:
            messagebox.showerror("Terkunci", "Tidak bisa menambah setelah KRS dikonfirmasi!")
            return

        mk_nama = self.cb_mk.get()
        jd_text = self.cb_jadwal.get()

        if not mk_nama or not jd_text:
            messagebox.showerror("Error", "Pilih mata kuliah & jadwal!")
            return

        sks, jd_raw = jadwal_data[mk_nama]
        kelas = jd_text.split(" - ")[0]
        hari = jd_text.split(" ")[2]
        jam = jd_text.split(" ")[3]
        mulai, selesai = jam.split("-")

        # tampilan dosen di baris terpisah
        dosen_multi = dosen_data.get(mk_nama, "-").replace(";", "\n")

        mk = MataKuliah(mk_nama, sks, dosen_multi)
        jd = Jadwal(hari, mulai, selesai, kelas)

        result = self.krs.tambah(mk, jd)
        if result != "OK":
            messagebox.showerror("Gagal", result)
            return

        no = self.krs.count()

        self.table.insert("", "end",
                          values=(no, mk.nama, mk.sks, kelas,
                                  f"{hari} {mulai}-{selesai}",
                                  mk.dosen,
                                  "X"))

    # FUNGSI DELETE KRS (DIBLOK SETELAH KONFIRMASI)
    def delete_row(self, event):
        # BLOK DELETE SAAT KRS TERKUNCI
        if self.krs_locked:
            messagebox.showwarning("KRS Terkunci",
                                   "KRS sudah dikonfirmasi.\nGunakan tombol *Edit KRS* untuk menghapus.")
            return

        col = self.table.identify_column(event.x)
        if col != "#7":  
            return

        row = self.table.identify_row(event.y)
        if not row:
            return

        idx = self.table.index(row)
        self.krs.hapus(idx)
        self.table.delete(row)

        # Re-number
        for i, item in enumerate(self.table.get_children()):
            vals = list(self.table.item(item, "values"))
            vals[0] = i + 1
            self.table.item(item, values=vals)

    # KONFIRMASI KRS
    def konfirmasi(self):
        if self.krs.count() != 10:
            messagebox.showerror("Gagal", "Harus tepat 10 mata kuliah!")
            return
        if self.krs.total_sks() != 20:
            messagebox.showerror("Gagal", "Total SKS harus 20!")
            return

        self.krs_locked = True
        self.btn_edit.config(state="normal")

        messagebox.showinfo("Berhasil", "KRS berhasil dikonfirmasi!")

    # UNLOCK KRS
    def unlock_krs(self):
        self.krs_locked = False
        messagebox.showinfo("Edit KRS", "KRS berhasil dibuka! Anda dapat menghapus kembali.")

# RUNNING PROGRAM
root = tk.Tk()
root.geometry("1400x800")
App(root)
root.mainloop()