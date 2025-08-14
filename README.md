# 手機雪花效果應用程式

一個使用 Kivy 開發的美麗雪花動畫應用程式，可以打包成 Android APK。

## 功能特色

- 🌨️ 即時雪花動畫效果
- 📱 觸控友好的手機界面  
- ⚙️ 可調整雪花數量 (20-300個)
- 🎮 簡單的開始/停止控制
- 🔋 自動暫停節省電池
- 🌈 支援橫向和直向模式

## 環境要求

### 開發環境設置

1. **安裝 Python 3.7+**
2. **安裝 Kivy**
   ```bash
   pip install kivy
   ```

3. **安裝 Buildozer (用於打包 APK)**
   ```bash
   pip install buildozer
   ```

4. **Linux 系統額外需求** (建議使用 Ubuntu)
   ```bash
   sudo apt update
   sudo apt install -y git zip unzip openjdk-8-jdk python3-pip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev
   ```

## 本地測試運行

直接在電腦上測試應用程式：

```bash
python main.py
```

## 打包成 Android APK

### 第一次打包設置

1. **初始化 Buildozer**
   ```bash
   buildozer init
   ```
   這會生成一個 `buildozer.spec` 檔案（已提供配置好的版本）

2. **安裝 Android 相關工具** (第一次會自動下載)
   ```bash
   buildozer android debug
   ```

### 打包指令

```bash
# 打包 Debug 版本 APK
buildozer android debug

# 打包 Release 版本 APK (需要簽名)
buildozer android release
```

### 打包完成後

APK 檔案會在 `bin/` 目錄下：
- Debug 版本: `bin/snoweffect-1.0-debug.apk`
- Release 版本: `bin/snoweffect-1.0-release-unsigned.apk`

## 安裝到手機

### 方法一：USB 安裝 (需要 ADB)

```bash
# 確保手機已開啟 USB 調試模式
adb install bin/snoweffect-1.0-debug.apk
```

### 方法二：直接傳輸

1. 將 APK 檔案傳輸到手機
2. 在手機上開啟「允許安裝未知來源應用程式」
3. 點擊 APK 檔案進行安裝

## 應用程式使用說明

### 主要功能

1. **開始/停止雪花**
   - 點擊「開始下雪」按鈕開始動畫
   - 再次點擊變成「停止下雪」按鈕停止動畫

2. **調整雪花數量**
   - 使用滑桿調整雪花數量 (20-300個)
   - 即時生效，無需重啟動畫

3. **關於資訊**
   - 點擊「關於應用程式」查看版本資訊

### 效能最佳化

- 應用程式會在暫停時自動停止動畫節省電池
- 建議雪花數量設置在 50-150 之間取得最佳效果
- 支援橫向和直向模式自動調整

## 故障排解

### 常見問題

1. **Buildozer 第一次運行很慢**
   - 正常現象，需要下載 Android SDK/NDK
   - 請耐心等待約 30-60 分鐘

2. **打包失敗**
   - 確保有足夠的磁碟空間 (至少 5GB)
   - 檢查網路連接是否正常
   - 嘗試刪除 `.buildozer` 目錄後重新打包

3. **APK 無法安裝**
   - 確保手機已開啟「允許未知來源」
   - 檢查 Android 版本是否 5.0+ (API 21+)

4. **動畫效能不佳**
   - 降低雪花數量
   - 關閉其他應用程式釋放記憶體

### 自訂修改

您可以在 `main.py` 中調整以下參數：

```python
# 雪花屬性
self.size = random.uniform(2, 8)        # 雪花大小
self.speed = random.uniform(1, 4)       # 下落速度
self.wind = random.uniform(-0.5, 0.5)   # 風向影響
self.alpha = random.uniform(0.3, 1.0)   # 透明度

# 背景顏色
Window.clearcolor = (0.1, 0.1, 0.3, 1)  # RGBA
```

## 版本資訊

- **版本**: 1.0
- **開發框架**: Kivy
- **支援平台**: Android 5.0+
- **支援架構**: ARM64, ARMv7

## 授權條款

本專案僅供學習和個人使用，請勿用於商業用途。