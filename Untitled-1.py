#!/usr/bin/env python3
# ==============================================================
# TUGAS 3 - METODE NUMERIK
# ==============================================================
from datetime import date
import copy

# ==============================================================
# Fungsi input NIM
# ==============================================================
def ask_nim():
    while True:
        nim = input("Masukkan 5 digit terakhir NIM Anda: ").strip()
        if len(nim) == 5 and nim.isdigit():
            return nim
        print("Input tidak valid! Masukkan tepat 5 digit angka (contoh: 10492).")

# ==============================================================
# Fungsi pendukung
# ==============================================================
def center_line(text, width=65):
    return text.center(width)

def separator_line(width=65):
    return "=" * width

def replace_nim_suffix(value, nim):
    return value.replace("10492", nim)

# ==============================================================
# Header tampilan
# ==============================================================
def print_header(nim):
    print(separator_line())
    print(center_line("TUGAS 3 - METODE NUMERIK"))
    print(center_line("PENYELESAIAN PERSAMAAN LINIER (GAUSS, GAUSS-JORDAN, GAUSS-SEIDEL)"))
    print(separator_line())
    print()
    print(center_line(f"NIM: {nim}"))
    print(center_line(f"Tanggal: {date.today()}"))
    print(separator_line())
    print()

# ==============================================================
# BAGIAN A - METODE ELIMINASI GAUSS (Soal 1–5)
# ==============================================================
def eliminasi_gauss(A, B):
    A = copy.deepcopy(A)
    B = copy.deepcopy(B)
    n = len(A)

    print("\nLangkah 1 : Matriks Augmentasi [A|B]")
    for i in range(n):
        print(f"{[round(x, 4) for x in A[i]]} | {round(B[i], 5)}")

    # Forward Elimination
    for i in range(n - 1):
        print(f"\nLangkah {i + 2} : Eliminasi ke bawah (Kolom {i + 1})")

        # Cek pivot nol -> tukar baris
        if abs(A[i][i]) < 1e-12:
            print(f"Pivot di baris {i+1} nol, mencari baris pengganti...")
            for k in range(i + 1, n):
                if abs(A[k][i]) > 1e-12:
                    A[i], A[k] = A[k], A[i]
                    B[i], B[k] = B[k], B[i]
                    print(f"Tukar Baris {i+1} dengan Baris {k+1}")
                    break

        for j in range(i + 1, n):
            if abs(A[i][i]) < 1e-12:
                continue
            faktor = A[j][i] / A[i][i]
            print(f"Baris {j + 1} = Baris {j + 1} - ({faktor:.4f}) × Baris {i + 1}")
            for k in range(i, n):
                A[j][k] -= faktor * A[i][k]
            B[j] -= faktor * B[i]

        print("\nMatriks setelah eliminasi:")
        for r in range(n):
            print(f"{[round(x, 4) for x in A[r]]} | {round(B[r], 5)}")

    # Back Substitution
    print("\nLangkah Akhir : Substitusi Balik")
    X = [0] * n
    for i in range(n - 1, -1, -1):
        sum_ax = sum(A[i][j] * X[j] for j in range(i + 1, n))
        X[i] = (B[i] - sum_ax) / A[i][i]
        print(f"x{i + 1} = ({B[i]:.5f} - {sum_ax:.5f}) / {A[i][i]:.5f} = {X[i]:.5f}")

    print("\nHasil Akhir:")
    for i in range(n):
        print(f"x{i + 1} = {X[i]:.5f}")

    return X

PROBLEMS_GAUSS = [
    ("SOAL 1", [[2.25, 3.40, 1.75], [3.10, 1.80, 4.20], [1.50, 2.60, 3.90]], ["13.10492", "16.31010", "14.03110"]),
    ("SOAL 2", [[3.00, 2.15, 5.10], [2.10, 3.40, 2.80], [1.05, 1.90, 4.00]], ["17.10492", "15.31010", "11.03110"]),
    ("SOAL 3", [[2.70, 1.30, 3.10], [3.20, 2.80, 4.50], [1.60, 2.10, 2.90]], ["12.10492", "19.31010", "10.03110"]),
    ("SOAL 4", [[1.40, 2.60, 3.20], [2.20, 3.10, 4.10], [3.00, 1.80, 5.00]], ["11.10492", "15.31010", "17.03110"]),
    ("SOAL 5", [[3.20, 2.10, 4.00], [1.30, 3.40, 2.50], [2.50, 1.60, 3.80]], ["16.10492", "12.31010", "14.03110"]),
]

def print_gauss_section(nim):
    print(center_line("=" * 21))
    print(center_line("METODE ELIMINASI GAUSS"))
    print(center_line("=" * 21))
    print()

    for soal, A, B_str in PROBLEMS_GAUSS:
        print("=========")
        print(f"{soal} • NIM: {nim}")
        B = [float(replace_nim_suffix(b, nim)) for b in B_str]
        for i in range(len(A)):
            pers = " + ".join([f"({A[i][j]:.2f})x{j + 1}" for j in range(len(A[i]))])
            print(f"{pers} = {B[i]:.5f}")
        eliminasi_gauss(A, B)
        print()

# ==============================================================
# BAGIAN B - METODE ELIMINASI GAUSS–JORDAN (Soal 6–10)
# ==============================================================
def gauss_jordan(A, B):
    A = copy.deepcopy(A)
    B = copy.deepcopy(B)
    n = len(A)

    print("\nLangkah 1 : Matriks Augmentasi [A|B] (awal)")
    for i in range(n):
        print(f"{[round(x,4) for x in A[i]]} | {round(B[i],5)}")

    # Proses kolom demi kolom
    for i in range(n):
        print(f"\nLangkah {i+2} : Pemilihan pivot & normalisasi untuk kolom {i+1}")

        pivot_row = max(range(i, n), key=lambda r: abs(A[r][i]))
        if abs(A[pivot_row][i]) < 1e-12:
            print(f"⚠️ Kolom {i+1} tidak memiliki pivot non-nol (semua hampir nol). Lanjutkan kolom berikutnya.")
            continue

        if pivot_row != i:
            A[i], A[pivot_row] = A[pivot_row], A[i]
            B[i], B[pivot_row] = B[pivot_row], B[i]
            print("Tukar Baris {} ↔ Baris {} (pivot paling besar).".format(i+1, pivot_row+1))

        pivot = A[i][i]
        A[i] = [val / pivot for val in A[i]]
        B[i] = B[i] / pivot
        print(f"Normalisasi Baris {i+1} dengan pivot = {pivot:.5f} → sekarang pivot = 1")
        print(f"Baris {i+1} = {[round(x,5) for x in A[i]]} | {round(B[i],5)}")

        for r in range(n):
            if r == i:
                continue
            factor = A[r][i]
            if abs(factor) < 1e-12:
                continue
            print(f"Nolkan entri A[{r+1}][{i+1}] dengan: Baris {r+1} = Baris {r+1} - ({factor:.5f})×Baris {i+1}")
            A[r] = [A[r][c] - factor * A[i][c] for c in range(n)]
            B[r] = B[r] - factor * B[i]

        print("\nMatriks setelah langkah ini:")
        for rr in range(n):
            print(f"{[round(x,6) for x in A[rr]]} | {round(B[rr],6)}")

    print("\nLangkah Akhir : Bentuk akhir [I | x]")
    for i in range(n):
        print(f"x{i+1} = {B[i]:.6f}")

    return B

PROBLEMS_JORDAN = [
    ("SOAL 6",
     [[1.10, 3.40, 2.10],
      [2.30, 1.20, 3.80],
      [3.50, 2.80, 1.60]],
     ["13.10492", "15.31010", "17.03110"]),

    ("SOAL 7",
     [[2.60, 1.40, 3.10],
      [3.20, 2.10, 4.20],
      [1.40, 3.60, 2.50]],
     ["12.10492", "18.31010", "15.03110"]),

    ("SOAL 8",
     [[3.30, 2.00, 4.10],
      [2.20, 3.50, 1.80],
      [1.30, 2.70, 3.60]],
     ["16.10492", "14.31010", "13.03110"]),

    ("SOAL 9",
     [[2.10, 3.30, 1.60],
      [3.40, 1.50, 4.10],
      [1.60, 2.40, 3.70]],
     ["14.10492", "19.31010", "16.03110"]),

    ("SOAL 10",
     [[3.00, 2.10, 5.00],
      [2.40, 1.50, 4.20],
      [1.50, 3.60, 2.30]],
     ["18.10492", "15.31010", "13.03110"])
]

def print_jordan_section(nim):
    print(separator_line())
    print(center_line("METODE ELIMINASI GAUSS–JORDAN"))
    print(separator_line())
    print()

    for soal, A, B_str in PROBLEMS_JORDAN:
        print("=========")
        print(f"{soal} • NIM: {nim}")
        B_replaced = [replace_nim_suffix(s, nim) for s in B_str]
        for i in range(len(A)):
            left = " + ".join([f"({A[i][j]:.2f})x{j+1}" for j in range(len(A[i]))])
            print(f"{left} = {B_replaced[i]}")
        Bnums = [float(x) for x in B_replaced]
        gauss_jordan(A, Bnums)
        print()

# ==============================================================
# BAGIAN C - METODE ITERASI GAUSS–SEIDEL (Soal 11–15)
# ==============================================================
def gauss_seidel(A, B, tol=1e-3, itermax=25):
    """
    Metode Iterasi Gauss–Seidel
    - Cetak semua langkah iterasi hingga konvergen atau itermax.
    """
    A = copy.deepcopy(A)
    B = copy.deepcopy(B)
    n = len(A)
    X = [0.0]*n

    print("\nLangkah 1 : Tebakan awal x(0) = 0, kriteria berhenti |Δx| < 10^-3")

    for it in range(1, itermax+1):
        print(f"\nIterasi ke-{it}:")
        Xbaru = X.copy()
        for i in range(n):
            s = sum(A[i][j]*Xbaru[j] for j in range(i)) + sum(A[i][j]*X[j] for j in range(i+1, n))
            Xbaru[i] = (B[i]-s)/A[i][i]
            print(f"x{i+1} = ({B[i]:.5f} - {s:.5f}) / {A[i][i]:.5f} = {Xbaru[i]:.5f}")
        err = [abs(Xbaru[i]-X[i]) for i in range(n)]
        print(f"Selisih (|Δx|): {[round(e,6) for e in err]}")
        if all(e < tol for e in err):
            print(f"\n✅ Konvergen dicapai pada iterasi ke-{it}")
            X = Xbaru
            break
        X = Xbaru

    print("\nHasil Akhir:")
    for i, xi in enumerate(X):
        print(f"x{i+1} = {xi:.5f}")
    return X

# ----- Soal 11–15 untuk Gauss–Seidel -----
PROBLEMS_SEIDEL = [
    ("SOAL 11",
     [[4.20, 1.30, 0.90],
      [2.10, 3.80, 1.40],
      [1.30, 2.60, 3.70]],
     ["15.10492", "14.31010", "13.03110"]),

    ("SOAL 12",
     [[3.10, 2.20, 1.50],
      [1.40, 4.60, 2.30],
      [1.90, 1.20, 3.80]],
     ["16.10492", "12.31010", "14.03110"]),

    ("SOAL 13",
     [[2.50, 1.60, 3.10],
      [3.40, 2.10, 1.80],
      [1.50, 2.90, 4.00]],
     ["14.10492", "18.31010", "11.03110"]),

    ("SOAL 14",
     [[3.60, 2.10, 1.40],
      [1.80, 3.50, 2.60],
      [2.10, 1.40, 3.90]],
     ["17.10492", "15.31010", "12.03110"]),

    ("SOAL 15",
     [[4.00, 1.50, 2.10],
      [2.30, 3.10, 1.80],
      [1.40, 2.50, 3.60]],
     ["18.10492", "16.31010", "14.03110"])
]

def print_seidel_section(nim):
    print(separator_line())
    print(center_line("METODE ITERASI GAUSS–SEIDEL"))
    print(separator_line())
    print()

    for soal, A, B_str in PROBLEMS_SEIDEL:
        print("=========")
        print(f"{soal} • NIM: {nim}")
        B_replaced = [replace_nim_suffix(s, nim) for s in B_str]
        for i in range(len(A)):
            pers = " + ".join([f"({A[i][j]:.2f})x{j+1}" for j in range(len(A[i]))])
            print(f"{pers} = {B_replaced[i]}")
        Bnums = [float(x) for x in B_replaced]
        gauss_seidel(A, Bnums)
        print()

    print(separator_line())
    print(center_line("✅ METODE GAUSS–SEIDEL (SOAL 11–15) SELESAI"))
    print(separator_line())

# ==============================================================
# MAIN
# ==============================================================
def main():
    nim = ask_nim()
    print_header(nim)
    print_gauss_section(nim)     # Bagian A (Soal 1–5)
    print_jordan_section(nim)    # Bagian B (Soal 6–10)
    print_seidel_section(nim)    # Bagian C (Soal 11–15)
    print(separator_line())
    print(center_line("✅ SEMUA METODE TELAH SELESAI TANPA ERROR"))
    print(separator_line())

if __name__ == "__main__":
    main()
