from flask import Flask, request
import google.generativeai as genai
import os

app = Flask(__name__)

# 🔑 Gemini API Key (Render üzerinde Environment Variables kısmına eklenecek)
genai.configure(api_key=os.environ["AIzaSyB7MdLCoV7jfnnB6suLoP2Uvc2Spl6uJvw"])

@app.route("/")
def home():
    return "✅ Gemini Backend Çalışıyor!"

# 📝 Metin çözümleme
@app.route("/solve_text", methods=["POST"])
def solve_text():
    question = request.data.decode("utf-8").strip()

    if not question:
        return "⚠️ Soru boş olamaz", 400

    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(question)

    return response.text  # ✅ sadece düz metin dönüyor

# 🖼️ Resim çözümleme
@app.route("/solve_image", methods=["POST"])
def solve_image():
    if "file" not in request.files:
        return "⚠️ Fotoğraf gönderilmedi", 400

    file = request.files["file"]

    # ✅ Gemini’ye yükle
    uploaded_file = genai.upload_file(file)

    # ✅ Kullanıcıdan dil tercihi al (opsiyonel)
    lang = request.form.get("lang", "tr")  # varsayılan Türkçe

    # ✅ Prompt hazırlama
    if lang == "tr":
        prompt = "Bu görseli Türkçe olarak açıkla."
    else:
        prompt = f"Describe this image in {lang}."

    # ✅ Görsel analizi
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content([uploaded_file, prompt])

    return response.text  # ✅ düz metin

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
