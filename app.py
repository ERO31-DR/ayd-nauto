# -*- coding: utf-8 -*-
import json
import os
from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)

DOSYA_ADI = "araclar.json"


def araclari_yukle():
  if os.path.exists(DOSYA_ADI):
    with open(DOSYA_ADI, "r", encoding="utf-8") as f:
      try:
        return json.load(f)
      except:
        return []
  return []


def araclari_kaydet(araclar):
  with open(DOSYA_ADI, "w", encoding="utf-8") as f:
    json.dump(araclar, f, ensure_ascii=False, indent=4)


@app.route("/")
def index():
  return render_template_string("""
    <!DOCTYPE html>
    <html lang="tr">
    <head>
        <meta charset="UTF-8">
        <title>AYDIN AUTO - API Sunucusu</title>
        <style>
            body { background: #111; color: #fff; font-family: Arial, sans-serif; margin: 0; padding: 40px; text-align: center; }
            h1 { color: #ff2a5f; }
            p { color: #888; }
        </style>
    </head>
    <body>
        <h1>AYDIN AUTO Backend Aktif!</h1>
        <p>Bu adres sitenin arkasinda calisan veri merkezidir.</p>
    </body>
    </html>
""")


@app.route("/api/araclar", methods=["GET"])
def get_araclar():
  araclar = araclari_yukle()
  return jsonify(araclar)


@app.route("/api/arac-ekle", methods=["POST"])
def arac_ekle():
  veri = request.json
  if veri:
    araclar = araclari_yukle()
    araclar.append(veri)
    araclari_kaydet(araclar)
    return jsonify({"durum": "basarili", "mesaj": "Arac basariyla eklendi!"})
  return jsonify({"durum": "hata", "mesaj": "Gecersiz veri!"}), 400


if __name__ == "__main__":
  port = int(os.environ.get("PORT", 5000))
  app.run(host="0.0.0.0", port=port)
