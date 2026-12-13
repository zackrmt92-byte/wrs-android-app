[app]
title = WRS UTC
package.name = wrsutc
package.domain = org.wrs
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json
version = 1.0
requirements = python3,kivy,plyer
orientation = portrait
fullscreen = 0

android.permissions = INTERNET,POST_NOTIFICATIONS,VIBRATE
android.api = 33
android.minapi = 21
android.archs = arm64-v8a

[buildozer]
log_level = 2
warn_on_root = 0