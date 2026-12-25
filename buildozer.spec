[app]

# App ka naam (phone par yahi dikhega)
title = AI Assistant

# Package ka naam (chhote akshar, bina space)
package.name = aiassistant
package.domain = com.krishna

# Source code kahan hai (main.py isi folder me hai)
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,txt,md

version = 1.0

# Zaroori libraries
requirements = python3,kivy,pyjnius

orientation = portrait
fullscreen = 0

# Permissions: internet, mic, camera/flash, vibrate, screen on rakhna
android.permissions = INTERNET,RECORD_AUDIO,CAMERA,FLASHLIGHT,VIBRATE,WAKE_LOCK,MODIFY_AUDIO_SETTINGS,FOREGROUND_SERVICE,ACCESS_NETWORK_STATE

# Android version settings
android.api = 33
android.minapi = 24
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a

# WebView ke liye
android.allow_backup = True
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
