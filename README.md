# Python_Audio_Volume

一個用於批量調整 MP3 音量的 Python 腳本工具。

## 功能說明

- 從 `origin` 資料夾讀取 MP3 檔案
- 調整音量（預設為 -7.84 dB）
- 將處理後的檔案輸出到 `output` 資料夾
- **原始檔案完全不會被修改**
- 支援子資料夾結構

## 安裝需求

### 1. 安裝 Python 套件

```bash
pip install pydub
```

### 2. 安裝 FFmpeg（處理 MP3 需要）

**Windows：**

使用 winget：
```bash
winget install ffmpeg
```

或使用 Chocolatey：
```bash
choco install ffmpeg
```

或從 [FFmpeg 官網](https://ffmpeg.org/download.html) 下載安裝。

**macOS：**
```bash
brew install ffmpeg
```

**Linux：**
```bash
sudo apt-get install ffmpeg
```

## 使用方法

### 1. 準備檔案

將要處理的 MP3 檔案放入 `origin` 資料夾中。

### 2. 執行腳本

```bash
python main.py
```

或

```bash
python3 main.py
```

### 3. 取得結果

處理完成的檔案會自動輸出到 `output` 資料夾中。

## 資料夾結構

```
Python_Audio_Volume/
├── main.py          # 主程式
├── origin/          # 輸入資料夾（放置要處理的 MP3）
├── output/          # 輸出資料夾（處理後的檔案）
└── README.md        # 說明文件
```

## 調整音量參數

在 `main.py` 中修改 `ADJUST_DB` 變數來調整音量：

```python
ADJUST_DB = -7.84  # 負數降低音量，正數提高音量
```

例如：
- `ADJUST_DB = -10` 會降低 10 dB
- `ADJUST_DB = 5` 會提高 5 dB

## 注意事項

- 原始檔案存放在 `origin` 資料夾中，不會被修改
- 如果 `output` 資料夾不存在，程式會自動建立
- 支援 `origin` 資料夾中的子資料夾結構
