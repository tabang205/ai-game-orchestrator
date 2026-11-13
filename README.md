# AI Game Orchestrator

Hệ thống điều phối AI Agent tự động hóa tác vụ game đa nền tảng kết hợp **Computer Vision (mss + OpenCV + RapidOCR)**, **Gemini NLP / Ollama Fallback**, và giao diện theo dõi thời gian thực **Tkinter Monitor**.

## Demo Hoạt Động

![AI Game Orchestrator Demo](assets/demo.webp)

> *Nếu trình duyệt không hỗ trợ Animated WebP, xem bản [GIF dự phòng](assets/demo.gif).*

## Tính năng chính

- **Top Heroes Snatcher & Caravan Assistant** (`games/top_heroes/gui_monitor.py`): Phát hiện cửa sổ game tự động, chuyển đổi profile `pc` / `mobile`, đặt chỉ tiêu túi lộc, theo dõi vùng quan sát ROI theo thời gian thực (~35 FPS, <4 ms/chu kỳ).
- **Ark Re-Code Daily Quest Agent** (`main.py`): Phân tích câu lệnh tự nhiên tiếng Việt bằng Gemini / LLM cục bộ để thiết lập cấu hình chạy và giới hạn tiêu hao năng lượng.

## Khởi chạy nhanh

```bash
# Chạy GUI theo dõi Top Heroes
python games/top_heroes/gui_monitor.py

# Chạy thử CLI Agent (Dry-run)
python main.py --max-mana 300 --dry-run
```
