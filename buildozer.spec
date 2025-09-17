[app]

(str) Title of your application
title = Bintelligence

(str) Package name
package.name = bintelligence

(str) Package domain (usually follows reverse domain notation)
package.domain = org.bintelligence

(str) Source code where the main.py live
source.dir = .

(list) Source files to include (let buildozer find them)
source.include_exts = py,png,jpg,kv,atlas

(list) List of directory to exclude from the bundle
source.exclude_dirs = tests, bin, Backend

(str) Application versioning
version = 1.0

(list) Application requirements
requirements = python3,kivy==2.3.1,kivymd==1.2.0,requests

(list) Supported orientations
orientation = portrait

(list) Permissions
android.permissions = INTERNET

(str) Android API to use
android.api = 31

(str) Minimum API required
android.minapi = 21

(str) Android NDK version to use
android.ndk = 25b

(list) The Android archs to build for. This makes your app compatible with more phones.
android.archs = arm64-v8a, armeabi-v7a

[buildozer]

(int) Log level (0 = error, 1 = info, 2 = debug (with command output))
log_level = 2

(int) Display warning when buildozer is run as root (0 = False, 1 = True)
warn_on_root = 1