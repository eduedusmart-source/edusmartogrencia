# Gemini Backend

Bu proje Flask kullanarak Gemini API'ye metin ve resim gönderip yanıt almanızı sağlar.

## 🚀 Kurulum

1. Gerekli paketleri yükleyin:
```bash
pip install -r requirements.txt
```

2. Ortam değişkeni olarak Gemini API anahtarınızı ayarlayın:
```bash
export GEMINI_API_KEY="your_api_key_here"
```

3. Sunucuyu başlatın:
```bash
python app.py
```

## 📌 Endpointler

- `/solve_text` → POST (raw text gönder, cevap düz metin)
- `/solve_image` → POST (form-data ile "file" parametresinde görsel yükle, opsiyonel "lang" parametresiyle dil seç)

Varsayılan cevap dili: **Türkçe**
