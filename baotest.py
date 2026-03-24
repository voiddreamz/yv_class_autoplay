import pyautogui
import time
import threading
import importlib
import importlib.util
import os

keyboard = None
if importlib.util.find_spec("keyboard") is not None:
    keyboard = importlib.import_module("keyboard")

# 开启安全防线：如果鼠标失控，把鼠标用力甩到屏幕四个角落任意一角，程序会自动停止！
pyautogui.FAILSAFE = True

stop_event = threading.Event()


def request_exit():
    if not stop_event.is_set():
        print("检测到 Esc，正在退出脚本...")
    stop_event.set()


def sleep_with_stop(seconds, interval=0.2):
    # 用短间隔轮询，确保按下 Esc 后能尽快停止。
    end_time = time.time() + seconds
    while time.time() < end_time:
        if stop_event.is_set():
            return
        remaining = end_time - time.time()
        time.sleep(min(interval, max(0, remaining)))

print("脚本启动！3秒后开始扫描屏幕...")
if keyboard is not None:
    keyboard.add_hotkey("esc", request_exit)
    print("热键已启用：按 Esc 可随时退出脚本。")
else:
    print("未安装 keyboard 库，Esc 热键不可用。可执行：pip install keyboard")

# ======= 增加：文件检测与 PyAutoGUI 状态自检 =======
print("\n--- 系统自检 ---")
screen_w, screen_h = pyautogui.size()
print(f"1. PyAutoGUI 运行正常，当前屏幕分辨率: {screen_w} x {screen_h}")

image_files = [
    'd:\\code\\yuketangjiaoben\\button_test.png'
]
missing_files = []
print("2. 检查图片文件是否导入成功：")
for img in image_files:
    if os.path.exists(img):
        print(f"  [成功] 找到文件: {img}")
    else:
        print(f"  [失败] 找不到文件: {img}")
        missing_files.append(img)

if missing_files:
    print(f"⚠️ 警告：缺少上述 {len(missing_files)} 个图片文件，脚本可能无法找到这些按钮！")
else:
    print("✅ 所有图片文件均已就绪。")
print("----------------\n")
button_test = pyautogui.locateCenterOnScreen('d:\\code\\yuketangjiaoben\\button_test.png', confidence=0.5, grayscale=True)
if button_test is not None:
    print(f"✅ 成功在屏幕上找到测试图片，坐标: {button_test}")
else:
    print("⚠️ 警告：无法在屏幕上找到测试图片，请确保图片内容与屏幕显示一致，或调整 confidence 参数。")