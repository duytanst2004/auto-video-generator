# Auto Video Generator

Công cụ tự động tạo video từ file văn bản: chuyển text thành giọng đọc (TTS), sinh phụ đề ASS có đồng bộ từng từ, và ghép với ảnh nền để xuất file MP4 — toàn bộ pipeline chạy tự động qua một lệnh duy nhất.

---

## Tính năng

- **Text-to-Speech** bằng Microsoft Edge TTS — giọng đọc tự nhiên, miễn phí
- **Phụ đề word-level** — đồng bộ chính xác từng từ với thời điểm phát âm
- **Bố cục phụ đề 3 vùng** — Top / Middle / Bottom luân phiên, tránh chồng chéo
- **Ảnh nền ngẫu nhiên** — tự chọn từ thư mục `background/` mỗi lần render
- **Xuất MP4** chuẩn 1920×1080, H.264 + AAC qua FFmpeg
- **Xử lý hàng loạt** — tự động quét và xử lý toàn bộ file `.txt` trong thư mục input

---

## Cấu trúc dự án

```
auto-video-generator/
├── main.py                     # Entry point: điều phối toàn bộ pipeline
├── config.py                   # Cấu hình: voice, đường dẫn, độ phân giải
│
├── tts/
│   └── edge_tts_engine.py      # Gọi Edge TTS, lấy audio + word timing
│
├── subtitle/
│   └── ass_generator.py        # Sinh file .ass với đồng bộ từng từ
│
├── video/
│   └── renderer.py             # Ghép ảnh + audio + phụ đề bằng FFmpeg
│
├── utils/
│   ├── audio.py                # Lấy duration audio bằng ffprobe
│   └── text.py                 # Tokenize và làm sạch văn bản
│
├── input/
│   └── stories/                # Đặt file .txt vào đây
│
├── background/                 # Ảnh nền (jpg/png), chọn ngẫu nhiên mỗi video
│
└── output/                     # Video, audio, phụ đề đầu ra
```

---

## Yêu cầu hệ thống

- Python 3.8+
- **FFmpeg** đã cài và có trong PATH
- Kết nối Internet (Edge TTS gọi API của Microsoft)

---

## Cài đặt

```bash
# 1. Clone repo
git clone https://github.com/duytanst2004/auto-video-generator.git
cd auto-video-generator

# 2. Tạo môi trường ảo
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux / macOS

# 3. Cài dependencies
pip install edge-tts

# 4. Cài FFmpeg (nếu chưa có)
# Windows: https://ffmpeg.org/download.html  →  thêm vào PATH

```

---

## Chạy chương trình

```bash
python main.py
```

Với mỗi file `.txt` trong `input/english/`, hệ thống tự động:

1. Đọc và làm sạch văn bản
2. Gọi Edge TTS → xuất `output/<tên>.mp3` + lấy word timing
3. Tạo phụ đề → xuất `output/<tên>.ass`
4. Render video → xuất `output/<tên>.mp4`

---

## Mô tả kỹ thuật

### Pipeline tổng thể

```
file .txt
    │
    ▼
Làm sạch văn bản (bỏ dấu ngoặc kép, khoảng trắng thừa)
    │
    ▼
Edge TTS stream  ──►  audio .mp3
    │                 word timing (start, end mỗi từ)
    ▼
ASS Generator   ──►  phụ đề .ass
    │                 (gộp từ theo max_chars, bố cục 3 vùng)
    ▼
FFmpeg render   ──►  video .mp4
                     (ảnh nền loop + audio + phụ đề burn-in)
```

## Demo

### Kết quả
![result.png](image/result.png)

Link: https://www.youtube.com/watch?v=btNQUczAHUg