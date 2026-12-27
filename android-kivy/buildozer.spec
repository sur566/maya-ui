[app]

title = MAYA AI
package.name = maya
package.domain = org.maya
source.dir = .
source.include_exts = py,gif,png,jpg,kv,atlas
version = 1.0.0

requirements = python3,kivy,pillow

orientation = portrait
fullscreen = 1

android.minapi = 23
android.archs = arm64-v8a
android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1
