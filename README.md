# Text to Speech API với Flask và edge-tts

Dự án này cung cấp một API đơn giản để chuyển đổi văn bản thành giọng nói (Text-to-Speech) hỗ trợ đa ngôn ngữ sử dụng thư viện `edge-tts` và `Flask`.

## Cài đặt

1.  Tạo môi trường ảo (khuyến nghị):
    ```bash
    python -m venv venv
    source venv/bin/activate  # Trên Windows: venv\Scripts\activate.bat
    ```

2.  Cài đặt các thư viện cần thiết:
    ```bash
    pip install -r requirements.txt
    ```

## Chạy ứng dụng

Chạy server Flask:

```bash
python app.py
```

Server sẽ khởi chạy tại `http://127.0.0.1:5001`.

## Tài liệu API

### 1. Lấy danh sách tất cả giọng đọc

*   **Endpoint:** `/voices`
*   **Method:** `GET`
*   **Ví dụ:** `curl http://127.0.0.1:5001/voices`

### 2. Chuyển đổi văn bản thành giọng nói (TTS)

*   **Endpoint:** `/tts`
*   **Method:** `POST`
*   **Content-Type:** `application/json`
*   **Body:**
    *   `text` (string): Văn bản cần đọc.
    *   `voice` (string): Mã giọng đọc (ShortName).

---

## Hướng dẫn chi tiết theo ngôn ngữ

Dưới đây là danh sách các giọng đọc phổ biến và ví dụ lệnh `curl` cho các ngôn ngữ bạn yêu cầu.

### 🇻🇳 Tiếng Việt (Vietnamese)
*   **Nữ:** `vi-VN-HoaiMyNeural`
*   **Nam:** `vi-VN-NamMinhNeural`

```bash
curl -X POST http://127.0.0.1:5001/tts \
  -H "Content-Type: application/json" \
  -d '{"text": "Xin chào, tôi là trợ lý ảo tiếng Việt.", "voice": "vi-VN-NamMinhNeural"}' \
  --output vietnamese.mp3
```

### 🇺🇸 Tiếng Anh (English - US)
*   **Nữ:** `en-US-AriaNeural`, `en-US-AnaNeural`
*   **Nam:** `en-US-GuyNeural`, `en-US-ChristopherNeural`

```bash
curl -X POST http://127.0.0.1:5001/tts \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello, welcome to our text to speech service.", "voice": "en-US-AriaNeural"}' \
  --output english.mp3
```

### 🇨🇳 Tiếng Trung (Chinese - Mandarin)
*   **Nữ:** `zh-CN-XiaoxiaoNeural`
*   **Nam:** `zh-CN-YunxiNeural`

```bash
curl -X POST http://127.0.0.1:5001/tts \
  -H "Content-Type: application/json" \
  -d '{"text": "你好，这是一个测试。", "voice": "zh-CN-XiaoxiaoNeural"}' \
  --output chinese.mp3
```

### 🇰🇷 Tiếng Hàn (Korean)
*   **Nữ:** `ko-KR-SunHiNeural`
*   **Nam:** `ko-KR-InJoonNeural`

```bash
curl -X POST http://127.0.0.1:5001/tts \
  -H "Content-Type: application/json" \
  -d '{"text": "안녕하세요, 반갑습니다.", "voice": "ko-KR-SunHiNeural"}' \
  --output korean.mp3
```

### 🇯🇵 Tiếng Nhật (Japanese)
*   **Nữ:** `ja-JP-NanamiNeural`
*   **Nam:** `ja-JP-KeitaNeural`

```bash
curl -X POST http://127.0.0.1:5001/tts \
  -H "Content-Type: application/json" \
  -d '{"text": "こんにちは、元気ですか？", "voice": "ja-JP-NanamiNeural"}' \
  --output japanese.mp3
```

### 🇩🇪 Tiếng Đức (German)
*   **Nữ:** `de-DE-KatjaNeural`
*   **Nam:** `de-DE-ConradNeural`

```bash
curl -X POST http://127.0.0.1:5001/tts \
  -H "Content-Type: application/json" \
  -d '{"text": "Hallo, wie geht es Ihnen?", "voice": "de-DE-KatjaNeural"}' \
  --output german.mp3
```

### 🇮🇹 Tiếng Ý (Italian)
*   **Nữ:** `it-IT-ElsaNeural`
*   **Nam:** `it-IT-DiegoNeural`

```bash
curl -X POST http://127.0.0.1:5001/tts \
  -H "Content-Type: application/json" \
  -d '{"text": "Ciao, come stai?", "voice": "it-IT-DiegoNeural"}' \
  --output italian.mp3
```

### 🇪🇸 Tiếng Tây Ban Nha (Spanish)
*   **Nữ:** `es-ES-ElviraNeural`
*   **Nam:** `es-ES-AlvaroNeural`

```bash
curl -X POST http://127.0.0.1:5001/tts \
  -H "Content-Type: application/json" \
  -d '{"text": "Hola, esto es una prueba.", "voice": "es-ES-ElviraNeural"}' \
  --output spanish.mp3
```

### 🇫🇷 Tiếng Pháp (French)
*   **Nữ:** `fr-FR-DeniseNeural`
*   **Nam:** `fr-FR-HenriNeural`

```bash
curl -X POST http://127.0.0.1:5001/tts \
  -H "Content-Type: application/json" \
  -d '{"text": "Bonjour, comment allez-vous?", "voice": "fr-FR-DeniseNeural"}' \
  --output french.mp3
```
