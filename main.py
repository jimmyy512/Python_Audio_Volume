ORIGIN_DIR = "origin"
OUTPUT_DIR = "output"
ADJUST_DB = -7.84

from pydub import AudioSegment
import os

# 確保 output 資料夾存在
os.makedirs(OUTPUT_DIR, exist_ok=True)

for root, dirs, files in os.walk(ORIGIN_DIR):
    for filename in files:
        if not filename.lower().endswith(".mp3"):
            continue

        # 原始檔案路徑
        origin_path = os.path.join(root, filename)
        
        # 計算相對路徑，保持子資料夾結構
        rel_path = os.path.relpath(origin_path, ORIGIN_DIR)
        output_path = os.path.join(OUTPUT_DIR, rel_path)
        
        # 確保輸出目錄存在
        output_dir = os.path.dirname(output_path)
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)
        
        print(f"處理中: {origin_path} -> {output_path}")
        audio = AudioSegment.from_file(origin_path)
        adjusted = audio + ADJUST_DB
        adjusted.export(output_path, format="mp3")

print("✅ 處理完成")
