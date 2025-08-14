[app]

# 應用程式基本資訊
title = 雪花效果
package.name = snoweffect
package.domain = com.example

# 主程式檔案
source.dir = .
source.include_exts = py,png,jpg,kv,atlas

# 版本資訊
version = 1.0
version.regex = __version__ = ['"]([^'"]*)['"]
version.filename = %(source.dir)s/main.py

# 需求套件
requirements = python3,kivy

# Android 特定設置
[buildozer]

# 構建目錄
bin_dir = ./bin

[app]
# 應用程式圖示 (可選，如果有圖示檔案的話)
# icon.filename = %(source.dir)s/data/icon.png

# 權限設置
android.permissions = 

# 最低 Android 版本
android.minapi = 21

# 目標 Android 版本
android.api = 31

# NDK 版本
android.ndk = 25b

# SDK 版本
android.sdk = 31

# 架構支援
android.archs = arm64-v8a, armeabi-v7a

# 方向設置 (portrait=直向, landscape=橫向, all=全部)
orientation = all

# 全螢幕模式
fullscreen = 0

# 應用程式描述
android.meta_data = com.example.snoweffect.description="Beautiful snow effect animation"

# 啟動畫面
# presplash.filename = %(source.dir)s/data/presplash.png

# 適配器主題
android.theme = "@android:style/Theme.NoTitleBar"

[buildozer]
# 日誌等級 (0 = 只顯示錯誤, 1 = 正常, 2 = 詳細)
log_level = 1

# 清理暫存檔案
warn_on_root = 1