import pyautogui
import time
import threading
import importlib
import importlib.util
import os
import cv2
import numpy as np

def locate_center_opencv(template_path, confidence=0.8):
    try:
        # 获取屏幕截图并转换格式
        screen = pyautogui.screenshot()
        screen_arr = np.array(screen)
        screen_gray = cv2.cvtColor(screen_arr, cv2.COLOR_RGB2GRAY)
        
        # 读取并在需要时灰度化模板图
        template = cv2.imread(template_path, cv2.IMREAD_GRAYSCALE)
        if template is None:
            return None
            
        h, w = template.shape
        # 使用OpenCV进行模板匹配
        res = cv2.matchTemplate(screen_gray, template, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)
        
        if max_val >= confidence:
            center_x = max_loc[0] + w // 2
            center_y = max_loc[1] + h // 2
            return (center_x, center_y)
        return None
    except Exception as e:
        print(f"OpenCV图像匹配报错: {e}")
        return None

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
    'd:\\code\\yuketangjiaoben\\next_button.png',
    'd:\\code\\yuketangjiaoben\\button_exit.png',
    'd:\\code\\yuketangjiaoben\\button_learncontent.png',
    'd:\\code\\yuketangjiaoben\\class_button.png',
    'd:\\code\\yuketangjiaoben\\button_play.png',
    'd:\\code\\yuketangjiaoben\\button_classtwo.png'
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
# =================================================

sleep_with_stop(3)
play_bool = 0

while not stop_event.is_set():
    try:
        print(f"\n[{time.strftime('%H:%M:%S')}] 开始新一轮屏幕扫描...")
        # 改用 OpenCV 的图像识别函数替换原来的 pyautogui.locateCenterOnScreen
        button_down = locate_center_opencv('d:\\code\\yuketangjiaoben\\next_button.png', confidence=0.9)
        button_exit = locate_center_opencv('d:\\code\\yuketangjiaoben\\button_exit.png', confidence=0.5)
        button_learncontent = locate_center_opencv('d:\\code\\yuketangjiaoben\\button_learncontent.png', confidence=0.5)
        button_class = locate_center_opencv('d:\\code\\yuketangjiaoben\\class_button.png', confidence=0.5)
        button_play = locate_center_opencv('d:\\code\\yuketangjiaoben\\button_play.png', confidence=0.9)
        button_classtwo = locate_center_opencv('d:\\code\\yuketangjiaoben\\button_classtwo.png', confidence=0.5)
        if button_down is not None:
            print("完成了！准备退出...")
            # 鼠标移动到该位置并点击
            while True:  # 这里可以加个循环，确保点击成功了（比如有个弹窗挡住了，点了没反应）
                if button_exit is not None and play_bool == 1:
                    pyautogui.click(button_exit)
                    play_bool = 0
                    break
                else:
                    print("未找到退出按钮，尝试其他操作...")
            print("退出完成，休息 10 秒...")
            sleep_with_stop(3)
            
        elif button_learncontent is not None:
            print("切换至学习内容目录...")
            pyautogui.click(button_learncontent)
            sleep_with_stop(3)
            while True:
                button_class = locate_center_opencv('d:\\code\\yuketangjiaoben\\class_button.png', confidence=0.5)
                button_classtwo = locate_center_opencv('d:\\code\\yuketangjiaoben\\button_classtwo.png', confidence=0.5)
                if button_class is not None:
                    print("准备点击课程...")
                    pyautogui.click(button_class)
                    sleep_with_stop(3)
                    break
                elif button_classtwo is not None:
                    print("准备点击课程...")
                    pyautogui.click(button_classtwo)
                    sleep_with_stop(3)
                    break
                else:
                    print("当前屏幕内没有未完成的课程，通过滚动鼠标查找...")
                    # 将鼠标移到屏幕右侧的课程列表区域（避免在左侧菜单栏滚动无效）
                    pyautogui.moveTo(screen_w * 0.7, screen_h * 0.5)
                    pyautogui.scroll(-500)  # 负数表示向下滚动
                    sleep_with_stop(2)

        elif button_play is not None and play_bool == 0:
            print("准备点击播放按钮...")
            pyautogui.click(button_play)
            sleep_with_stop(3)
            play_bool = 1

        else:
            print(f"[{time.strftime('%H:%M:%S')}] 扫描完成，未发现目标按钮")
            # pyautogui.moveTo(screen_w * 0.7, screen_h * 0.5)
            # pyautogui.scroll(-300)
            sleep_with_stop(2)

    except Exception as e:
        print(f"[{time.strftime('%H:%M:%S')}] 发生错误或未找到: {type(e).__name__} - {e}")
        sleep_with_stop(2)

if keyboard is not None:
    keyboard.clear_all_hotkeys()

print("脚本已退出。")