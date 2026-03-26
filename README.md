# 🎓 雨课堂自动播放脚本

基于 PyAutoGUI 和 OpenCV 实现的雨课堂屏幕自动点击工具，解放双手，自动完成视频课程播放。

---

## ✨ 功能特性

- ✅ **自动识别播放按钮** - 使用OpenCV模板匹配，精准定位
- ✅ **自动切换课程** - 自动点击学习内容目录，依次播放课程
- ✅ **智能滚动查找** - 自动滚动屏幕查找未完成课程
- ✅ **安全停止机制** - 鼠标甩至屏幕四角自动停止，防止失控
- ✅ **快捷键退出** - 按 `Ctrl+Shift+X` 随时退出程序
- ✅ **系统自检** - 启动时自动检测图片文件是否就绪

---

## 🚧 开发计划 (Roadmap)

| 功能 | 状态 | 说明 |
|------|------|------|
| 二倍速自动实现 | 🔲 待开发 | 自动检测并点击倍速按钮 |
| 封装为EXE可执行文件 | 🔲 待开发 | 使用PyInstaller打包，一键运行 |
| 后台运行/虚拟屏幕 | 🔲 待开发 | 推荐方案：Playwright无头浏览器 |

---

## 📦 依赖安装

```bash
pip install pyautogui opencv-python numpy keyboard
```

或使用 requirements.txt（推荐）：

```bash
pip install -r requirements.txt
```

---

## 🎮 使用方法

### 1. 准备图片模板

将以下图片文件放置于脚本同目录下：

| 文件名 | 用途 |
|--------|------|
| `play.png` | 播放按钮 |
| `exit.png` | 退出按钮 |
| `learn_content.png` | 学习内容目录按钮 |
| `class_1.png` | 课程按钮（样式1） |
| `class_2.png` | 课程按钮（样式2） |
| `next.png` | 下一页/完成按钮 |

### 2. 运行脚本

```bash
python autoplay.py
```

### 3. 快捷操作

| 操作 | 快捷键 |
|------|--------|
| 退出程序 | `Ctrl+Shift+X` |
| 紧急停止 | 鼠标甩至屏幕四角 |

---

## ⚙️ 配置说明

### 识别置信度调整

如果识别不准确，可在代码中调整 `confidence` 参数：

| 参数值 | 效果 |
|--------|------|
| 0.5 | 宽松匹配，可能误识别 |
| 0.8 | 平衡（推荐） |
| 0.9 | 严格匹配，精确但可能漏识别 |

### 扫描间隔调整

修改 `sleep_with_stop()` 的参数调整扫描频率：

```python
sleep_with_stop(2)  # 扫描间隔2秒
```

---

## 📁 项目结构

```
yv_class_autoplay/
├── autoplay.py           # 主程序
├── baotest.py            # 测试脚本
├── play.png              # 播放按钮模板
├── exit.png              # 退出按钮模板
├── learn_content.png     # 学习内容按钮模板
├── class_1.png           # 课程按钮模板
├── class_2.png           # 课程按钮模板（备选）
├── next.png              # 下一页按钮模板
└── README.md             # 说明文档
```

---

## 🔧 高级功能开发计划

### 二倍速实现

计划添加自动检测倍速按钮并点击切换至二倍速的功能：

```python
button_speed = locate_center_opencv(get_image_path(IMG_SPEED_2X), confidence=0.8)
if button_speed is not None:
    pyautogui.click(button_speed)
```

### EXE打包方案

使用 PyInstaller 一键打包：

```bash
pip install pyinstaller
pyinstaller --onefile --windowed autoplay.py
```

### 后台运行方案（推荐）

当前方案基于屏幕点击，会占用主屏幕。**推荐升级为 Playwright 无头浏览器方案**：

- 完全后台运行，不干扰其他工作
- 直接操作DOM，无需图像识别
- 更稳定、更快速
- 支持多任务并行

---

## ⚠️ 注意事项

1. **首次使用**：请确保截取的按钮图片清晰且与屏幕显示一致
2. **分辨率**：建议在固定分辨率下运行，避免识别失败
3. **网络延迟**：点击后等待3秒确保页面加载完成
4. **安全机制**：如程序失控，快速将鼠标甩至屏幕角落即可停止

---

## 📄 License

MIT License

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！