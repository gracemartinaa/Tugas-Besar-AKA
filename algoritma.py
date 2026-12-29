import time
import pandas as pd

# 1. Membaca dataset
data = pd.read_csv("destinasi.csv")

# 2. Mengambil kolom yang dibutuhkan (beserta City & Category untuk tampilan informatif)
destinasi = data[["Place_Name", "Price", "Rating", "City", "Category"]].copy()

# 3. Mengubah harga menjadi satuan ribuan rupiah
destinasi["Price"] = destinasi["Price"] // 1000


def knapsack_iterative(i, anggaran, harga, rating):
    hasil = []

    for k in range(i + 1):
        baris = [0.0] * (anggaran + 1)
        hasil.append(baris)

    for k in range(1, i + 1):
        h = harga[k - 1]
        r = rating[k - 1]

        for j in range(anggaran + 1):
            if h > j:
                hasil[k][j] = hasil[k - 1][j]
            else:
                val_ambil = r + hasil[k - 1][j - h]
                if val_ambil > hasil[k - 1][j]:
                    hasil[k][j] = val_ambil
                else:
                    hasil[k][j] = hasil[k-1][j]
    return hasil


def cari_kombinasi_iterative(anggaran_ribu):
    """
    Menjalankan Knapsack Iteratif dan melakukan backtracking kombinasi destinasi terpilih
    sesuai logika algoritma pengguna.
    """
    harga = destinasi["Price"].tolist()
    rating = destinasi["Rating"].tolist()
    n = len(destinasi)

    start_time = time.perf_counter()
    tabel = knapsack_iterative(n, anggaran_ribu, harga, rating)
    max_rating = tabel[n][anggaran_ribu]

    kombinasi = []
    sisa_anggaran = anggaran_ribu
    i = n

    while i > 0:
        harga_item = harga[i - 1]
        rating_item = rating[i - 1]

        if harga_item <= sisa_anggaran:
            tidak_ambil = tabel[i - 1][sisa_anggaran]
            ambil = rating_item + tabel[i - 1][sisa_anggaran - harga_item]

            if ambil > tidak_ambil:
                kombinasi.append({
                    "nama": destinasi.iloc[i - 1]["Place_Name"],
                    "harga": int(harga_item),
                    "rating": float(rating_item),
                    "kota": destinasi.iloc[i - 1]["City"],
                    "kategori": destinasi.iloc[i - 1]["Category"],
                })
                sisa_anggaran -= harga_item

        i -= 1

    elapsed_ms = (time.perf_counter() - start_time) * 1000.0
    kombinasi.reverse()

    total_harga = sum(item["harga"] for item in kombinasi)
    total_rating = round(sum(item["rating"] for item in kombinasi), 2)

    return {
        "kombinasi": kombinasi,
        "total_harga": total_harga,
        "total_rating": total_rating,
        "max_rating": round(max_rating, 2),
        "waktu_ms": round(elapsed_ms, 4),
    }


def knapsack_rekursif(i, anggaran, harga_list, rating_list, memo):
    if i == 0:
        return 0.0

    state = (i, anggaran)

    if state in memo:
        return memo[state]

    h = harga_list[i - 1]
    r = rating_list[i - 1]

    if anggaran < h:
        memo[state] = knapsack_rekursif(i - 1, anggaran, harga_list, rating_list, memo)
    else:
        tidak_ambil = knapsack_rekursif(i - 1, anggaran, harga_list, rating_list, memo)
        ambil = knapsack_rekursif(i - 1, anggaran - h, harga_list, rating_list, memo) + r

        if ambil > tidak_ambil:
            memo[state] = ambil
        else:
            memo[state] = tidak_ambil

    return memo[state]

def jalankan_rekursif_saja(anggaran_ribu):
    harga_list = destinasi["Price"].tolist()
    rating_list = destinasi["Rating"].tolist()
    n = len(destinasi)
    memo = {}

    start_time = time.perf_counter()

    hasil = knapsack_rekursif(n, anggaran_ribu, harga_list, rating_list, memo)

    elapsed_ms = (time.perf_counter() - start_time) * 1000.0

    return round(hasil, 2), round(elapsed_ms, 4)


def jalankan_iteratif_saja(anggaran_ribu):
    """
    Menjalankan Knapsack Iteratif (Bottom-Up DP) untuk pengukuran running time.
    """
    harga_list = destinasi["Price"].tolist()
    rating_list = destinasi["Rating"].tolist()
    n = len(destinasi)

    start_time = time.perf_counter()
    tabel = knapsack_iterative(n, anggaran_ribu, harga_list, rating_list)
    hasil = tabel[n][anggaran_ribu]
    elapsed_ms = (time.perf_counter() - start_time) * 1000.0
    return round(hasil, 2), round(elapsed_ms, 4)


def daftar_titik_anggaran(anggaran_ribu):
    """
    Menghasilkan daftar titik sampel anggaran dari 0 hingga anggaran_ribu
    untuk dievaluasi satu per satu secara bertahap pada grafik.
    """
    if anggaran_ribu <= 0:
        return [0]
    jumlah_titik = min(10, max(6, anggaran_ribu // 250 + 1))
    step = max(1, anggaran_ribu // jumlah_titik)
    titik_anggaran = list(range(0, anggaran_ribu, step))
    if titik_anggaran[-1] != anggaran_ribu:
        titik_anggaran.append(anggaran_ribu)
    return titik_anggaran


def hitung_satu_titik(anggaran_ribu):
    """
    Menghitung waktu eksekusi Iteratif dan Rekursif untuk tepat satu nilai anggaran.
    """
    _, t_iter = jalankan_iteratif_saja(anggaran_ribu)
    _, t_rek = jalankan_rekursif_saja(anggaran_ribu)
    return {
        "anggaran": anggaran_ribu,
        "iteratif": t_iter,
        "rekursif": t_rek,
    }


def analisis_perbandingan(anggaran_ribu):
    titik_anggaran = daftar_titik_anggaran(anggaran_ribu)
    labels = []
    waktu_iteratif = []
    waktu_rekursif = []

    for b in titik_anggaran:
        res = hitung_satu_titik(b)
        labels.append(b)
        waktu_iteratif.append(res["iteratif"])
        waktu_rekursif.append(res["rekursif"])

    return {
        "labels": labels,
        "iteratif": waktu_iteratif,
        "rekursif": waktu_rekursif,
        "anggaran_akhir": anggaran_ribu,
        "waktu_iteratif_akhir": waktu_iteratif[-1],
        "waktu_rekursif_akhir": waktu_rekursif[-1],
    }


def semua_destinasi():
    records = []
    for idx, row in destinasi.iterrows():
        records.append({
            "id": int(idx) + 1,
            "nama": row["Place_Name"],
            "harga": int(row["Price"]),
            "rating": float(row["Rating"]),
            "kota": row["City"],
            "kategori": row["Category"],
        })
    return records
