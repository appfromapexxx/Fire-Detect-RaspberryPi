# 🔥 Fire-Detect-RaspberryPi

基於 Raspberry Pi 的智慧火災偵測與 LINE 即時警報通知系統。

![Fire Detection System](https://github.com/appfromapexxx/Fire-Detect-RaspberryPi/blob/main/1.png)

## ✨ 功能特色

- 🔥 **即時火焰偵測** - 使用火焰感測器監控環境
- 📱 **LINE 即時通知** - 偵測到火災時自動發送警報與現場照片
- 📷 **自動拍照存證** - 使用 Pi Camera 拍攝現場狀況
- 🔊 **蜂鳴器警報** - 本地聲音警報提醒
- 🌐 **Web 監控介面** - 即時查看偵測狀態
- 📹 **Motion 串流** - 即時影像串流監控

---

## 🛠 硬體需求

| 元件 | 說明 | GPIO 腳位 |
|------|------|-----------|
| Raspberry Pi | 建議 Pi 3B+ 或以上 | - |
| 火焰感測器 | 紅外線火焰感測模組 | GPIO 14 (BCM) |
| 蜂鳴器 | 有源或無源蜂鳴器 | GPIO 12 (BCM) |
| Pi Camera | Raspberry Pi 官方相機模組 | CSI 介面 |

### 接線圖

```
Raspberry Pi          火焰感測器
─────────────         ───────────
3.3V/5V        ────   VCC (電源)
GND            ────   GND (接地)
GPIO 14        ────   DO  (數位輸出)

Raspberry Pi          蜂鳴器
─────────────         ──────
GPIO 12        ────   + (正極)
GND            ────   - (負極)
```

---

## 📦 安裝步驟

### 1. 複製專案

```bash
git clone https://github.com/appfromapexxx/Fire-Detect-RaspberryPi.git
cd Fire-Detect-RaspberryPi
```

### 2. 安裝 uv 套件管理器

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 3. 安裝 Python 依賴

```bash
uv sync
```

### 4. 安裝 Raspberry Pi 專用套件

```bash
sudo apt update
sudo apt install python3-rpi.gpio python3-picamera motion
```

### 5. 設定環境變數

```bash
# 複製範例檔案
cp .env.example .env

# 編輯 .env 填入實際值
nano .env
```

#### 環境變數說明

| 變數名稱 | 說明 | 範例 |
|----------|------|------|
| `LINE_NOTIFY_TOKEN` | LINE Notify 權杖 | `AbCdEfGhIjKlMnOpQrStUvWxYz` |
| `API_BASE_URL` | 酒精感測 API 位址 (選填) | `http://192.168.1.100:3000` |

#### 取得 LINE Notify Token

1. 前往 [LINE Notify](https://notify-bot.line.me/my/)
2. 登入 LINE 帳號
3. 點選「發行權杖」
4. 選擇要通知的聊天室
5. 複製產生的 Token 至 `.env`

---

## 🚀 執行方式

### 啟動完整系統 (包含 LINE 通知)

```bash
uv run python3 line.py
```

這會自動啟動：

- Motion 串流服務
- 火災偵測 Web 介面 (Port 7002)
- 酒精感測 Web 介面 (Port 8002)

### 僅啟動 Web 監控介面

```bash
# 火災偵測介面
uv run python3 app.py

# 酒精感測介面  
uv run python3 app1.py
```

---

## 🌐 Web 介面

啟動後可透過瀏覽器存取：

| 功能 | 網址 |
|------|------|
| 火災偵測 | `http://<Raspberry Pi IP>:7002` |
| 酒精感測 | `http://<Raspberry Pi IP>:8002` |

介面每 2 秒自動更新狀態。

---

## 📁 專案結構

```
Fire-Detect-RaspberryPi/
├── app.py              # 火災偵測 Flask Web 伺服器
├── app1.py             # 酒精感測 Flask Web 伺服器
├── line.py             # 主控制程式 (LINE 通知 + 警報)
├── pyproject.toml      # uv 依賴設定
├── .env.example        # 環境變數範例
├── .gitignore          # Git 忽略檔案
├── templates/
│   ├── index.html      # 火災偵測頁面
│   └── index1.html     # 酒精感測頁面
└── static/
    ├── css/
    │   └── style.css   # 現代化樣式
    ├── fire.png        # 火災圖示
    ├── fireblue.png    # 安全圖示
    └── *cup.png        # 酒精濃度圖示
```

---

## 📸 系統截圖

| 安全狀態 | 警報狀態 |
|----------|----------|
| ![Safe](https://github.com/appfromapexxx/Fire-Detect-RaspberryPi/blob/main/2.png) | ![Danger](https://github.com/appfromapexxx/Fire-Detect-RaspberryPi/blob/main/3.png) |

---

## 📄 授權

MIT License
