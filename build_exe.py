"""
build_exe.py — Tự động đóng gói TopHeroesBot thành file .exe độc lập,
xóa bản cũ trước khi xuất bản và lưu chuẩn tại D:\\Antigravity\\data\\top_heroes\\TopHeroesBot
(đồng thời ánh xạ Junction sang D:\\File_exe\\TopHeroesBot).
"""

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST_DIR = Path("D:/Antigravity/data/top_heroes/TopHeroesBot")
LEGACY_ROOT = Path("D:/File_exe")
LEGACY_SUBDIR = LEGACY_ROOT / "TopHeroesBot"

DIST_DIR.mkdir(parents=True, exist_ok=True)

# 1. Xóa sạch bản .exe cũ trong DIST_DIR và các file rải rác ở D:\File_exe gốc (nếu có)
old_exe = DIST_DIR / "TopHeroesBot.exe"
if old_exe.exists():
    old_exe.unlink()

for stray_name in ("TopHeroesBot.exe", "config.json", "snatcher.log"):
    stray_file = LEGACY_ROOT / stray_name
    if stray_file.is_file():
        stray_file.unlink()

config_src = ROOT / "games" / "top_heroes" / "config.json"
targets_src = ROOT / "games" / "top_heroes" / "targets"

cmd = [
    sys.executable, "-m", "PyInstaller",
    "--noconsole",
    "--onefile",
    "--name", "TopHeroesBot",
    "--distpath", str(DIST_DIR),
    "--workpath", str(ROOT / "build"),
    "--specpath", str(ROOT),
    "--add-data", f"{config_src};games/top_heroes",
    "--add-data", f"{targets_src};games/top_heroes/targets",
    "--hidden-import", "win32gui",
    "--hidden-import", "win32con",
    "--hidden-import", "win32process",
    "--hidden-import", "PIL",
    "--hidden-import", "PIL.Image",
    "--hidden-import", "PIL.ImageTk",
    "--hidden-import", "cv2",
    "--hidden-import", "mss",
    "--hidden-import", "numpy",
    "--hidden-import", "tkinter",
    "--hidden-import", "tkinter.ttk",
    "--hidden-import", "tkinter.messagebox",
    "--paths", str(ROOT / "src"),
    "--paths", str(ROOT),
    "--clean",
    str(ROOT / "run_top_heroes_lucky_bag.py"),
]

res = subprocess.run(cmd, cwd=str(ROOT), check=False)
if res.returncode != 0:
    sys.exit(res.returncode)

# 2. Luôn cập nhật config.json mới nhất sang DIST_DIR
config_dest = DIST_DIR / "config.json"
shutil.copy2(config_src, config_dest)

exe_path = DIST_DIR / "TopHeroesBot.exe"
if not exe_path.exists():
    sys.exit(1)
