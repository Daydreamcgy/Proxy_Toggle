# Proxy Toggle (代理开关)

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Windows](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

一个极致轻便、优雅的 Windows 系统代理一键切换工具。支持系统托盘运行、实时状态同步以及快捷弹窗提示。

## ✨ 功能特性

- **一键切换**：点击托盘图标或再次双击程序即可快速开启/关闭系统代理。
- **状态预览**：托盘图标实时显示当前状态（绿色开启，红色关闭）。
- **优雅弹窗**：切换时在屏幕右下角显示精致的短时弹窗提醒。
- **单实例运行**：自动检测已运行实例，避免图标堆积，双击新实例直接触发状态切换。
- **双击快捷操作**：双击托盘图标即可完成切换，无需右键菜单。
- **轻量无感知**：占用极低系统资源，后台静默运行。

## 🚀 快速开始

### 直接运行 (推荐)
1. 前往 [Releases](https://github.com/Daydreamcgy/Proxy_Toggle/releases) 下载最新的 `proxy_toggle.exe`。
2. 双击运行即可在右下角看到图标。

### 源码运行
如果你想在本地开发环境运行：

1. **克隆仓库**
   ```bash
   git clone https://github.com/Daydreamcgy/Proxy_Toggle.git
   cd Proxy_Toggle
   ```

2. **安装依赖**
   ```bash
   pip install pystray Pillow
   ```

3. **运行程序**
   ```bash
   python proxy_toggle.py
   ```

## 🛠️ 构建指南

如果你想自行打包成 EXE 文件，可以使用项目提供的 `build.py` 脚本：

bash
pip install pyinstaller
python build.py

打包后的文件将存放在 `dist` 目录下。

## 📂 项目结构

- `proxy_toggle.py`: 核心逻辑代码。
- `build.py`: 自动化打包脚本。
- `on.ico / off.ico`: 状态图标文件。
- `.gitignore`: 忽略无需上传的开发文件。

## 📄 开源协议

本项目采用 [MIT License](LICENSE) 开源协议。