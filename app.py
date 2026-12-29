import sys
from flask import Flask, render_template, request, jsonify
from algoritma import (
    cari_kombinasi_iterative,
    analisis_perbandingan,
    daftar_titik_anggaran,
    hitung_satu_titik,
    semua_destinasi,
)

sys.setrecursionlimit(5000)

app = Flask(__name__)
MAX_BUDGET = 15000  # Hingga Rp 15.000.000 (15.000 ribu rupiah)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/budget")
def budget():
    return render_template("budget.html")


@app.route("/hasil")
def hasil():
    raw_budget = request.args.get("budget", default=100, type=int)
    anggaran = max(0, min(raw_budget, MAX_BUDGET))
    return render_template("hasil.html", anggaran=anggaran)


@app.route("/api/rekomendasi")
def api_rekomendasi():
    raw_budget = request.args.get("budget", default=100, type=int)
    anggaran = max(0, min(raw_budget, MAX_BUDGET))
    result = cari_kombinasi_iterative(anggaran)
    return jsonify({
        "status": "ok",
        "anggaran": anggaran,
        **result
    })


@app.route("/analisis")
def analisis():
    raw_budget = request.args.get("budget", default=100, type=int)
    anggaran = max(0, min(raw_budget, MAX_BUDGET))
    titik_anggaran = daftar_titik_anggaran(anggaran)
    return render_template("analisis.html", anggaran=anggaran, titik_anggaran=titik_anggaran)


@app.route("/api/analisis")
def api_analisis():
    raw_budget = request.args.get("budget", default=100, type=int)
    anggaran = max(0, min(raw_budget, MAX_BUDGET))
    data_grafik = analisis_perbandingan(anggaran)
    return jsonify({
        "status": "ok",
        **data_grafik
    })


@app.route("/api/analisis-step")
def api_analisis_step():
    raw_budget = request.args.get("budget", default=0, type=int)
    anggaran = max(0, min(raw_budget, MAX_BUDGET))
    step_result = hitung_satu_titik(anggaran)
    return jsonify({
        "status": "ok",
        **step_result
    })


@app.route("/destinasi")
def destinasi():
    return render_template("destinasi.html")


@app.route("/api/destinasi")
def api_destinasi():
    data = semua_destinasi()
    kotas = sorted(list({item["kota"] for item in data}))
    kategoris = sorted(list({item["kategori"] for item in data}))
    return jsonify({
        "status": "ok",
        "total": len(data),
        "kotas": kotas,
        "kategoris": kategoris,
        "items": data,
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)