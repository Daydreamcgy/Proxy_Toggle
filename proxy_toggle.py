import winreg
import ctypes
import time
import tkinter as tk
from tkinter import messagebox
import sys
import os
import threading
from PIL import Image
import pystray
from pystray import MenuItem as item

def get_resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

def set_proxy(enable):
    INTERNET_SETTINGS = winreg.OpenKey(winreg.HKEY_CURRENT_USER,
        r'Software\Microsoft\Windows\CurrentVersion\Internet Settings',
        0, winreg.KEY_ALL_ACCESS)
    
    winreg.SetValueEx(INTERNET_SETTINGS, 'ProxyEnable', 0, winreg.REG_DWORD, 1 if enable else 0)
    
    # Tell Windows that the settings have changed
    INTERNET_OPTION_REFRESH = 37
    INTERNET_OPTION_SETTINGS_CHANGED = 39
    internet_set_option = ctypes.windll.wininet.InternetSetOptionW
    internet_set_option(0, INTERNET_OPTION_REFRESH, 0, 0)
    internet_set_option(0, INTERNET_OPTION_SETTINGS_CHANGED, 0, 0)
    winreg.CloseKey(INTERNET_SETTINGS)

def get_proxy_status():
    try:
        INTERNET_SETTINGS = winreg.OpenKey(winreg.HKEY_CURRENT_USER,
            r'Software\Microsoft\Windows\CurrentVersion\Internet Settings',
            0, winreg.KEY_READ)
        value, type = winreg.QueryValueEx(INTERNET_SETTINGS, 'ProxyEnable')
        winreg.CloseKey(INTERNET_SETTINGS)
        return value == 1
    except Exception:
        return False

def show_message(text, icon_path):
    def create_window():
        root = tk.Tk()
        root.overrideredirect(True)
        root.attributes("-topmost", True)
        
        # Position at bottom right corner
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        width, height = 220, 60
        margin = 20
        x = screen_width - width - margin
        y = screen_height - height - margin - 40  # 40px offset for taskbar
        root.geometry(f'{width}x{height}+{x}+{y}')
        
        # 设置窗口图标
        if os.path.exists(icon_path):
            try:
                root.iconbitmap(icon_path)
            except:
                pass

        label = tk.Label(root, text=text, font=("微软雅黑", 11), bg="#2c3e50", fg="white", padx=10, pady=10)
        label.pack(expand=True, fill="both")
        root.configure(bg="#2c3e50")

        root.after(1000, root.destroy)
        root.mainloop()

    # 在新线程中运行窗口以防阻塞托盘
    threading.Thread(target=create_window, daemon=True).start()

def on_toggle(icon, item=None):
    current_status = get_proxy_status()
    new_status = not current_status
    set_proxy(new_status)
    
    # 更新图标和提示
    icon.icon = Image.open(get_resource_path("on.ico" if new_status else "off.ico"))
    icon.title = f"代理: {'开启' if new_status else '关闭'}"
    
    status_text = "ON" if new_status else "OFF"
    message = f"PROXY「{status_text}」"
    icon_path = get_resource_path("on.ico" if new_status else "off.ico")
    show_message(message, icon_path)

def on_exit(icon, item):
    icon.stop()

def setup_tray():
    current_status = get_proxy_status()
    icon_name = "on.ico" if current_status else "off.ico"
    image = Image.open(get_resource_path(icon_name))
    
    menu = (
        item('切换状态', on_toggle, default=True),
        item('退出', on_exit),
    )
    
    icon = pystray.Icon("proxy_toggle", image, f"代理: {'开启' if current_status else '关闭'}", menu)
    
    # 启动一个后台线程定期检查代理状态，以便同步图标
    def check_status_loop():
        last_status = get_proxy_status()
        while True:
            time.sleep(1)
            try:
                current = get_proxy_status()
                if current != last_status:
                    last_status = current
                    icon.icon = Image.open(get_resource_path("on.ico" if current else "off.ico"))
                    icon.title = f"代理: {'开启' if current else '关闭'}"
            except:
                pass
                
    threading.Thread(target=check_status_loop, daemon=True).start()
    icon.run()

if __name__ == "__main__":
    # 单实例检测：创建一个全局互斥量
    import ctypes
    from ctypes import wintypes

    # 使用一个唯一的名称来标识这个程序
    mutex_name = "Global\\ProxyToggle_SingleInstance_Mutex"
    kernel32 = ctypes.windll.kernel32
    
    # 尝试创建互斥量
    mutex = kernel32.CreateMutexW(None, False, mutex_name)
    last_error = kernel32.GetLastError()

    # 如果错误码是 ERROR_ALREADY_EXISTS (183)，说明已经有一个实例在运行了
    if last_error == 183:  # ERROR_ALREADY_EXISTS
        # 此时只需执行切换代理的逻辑，然后显示弹窗并退出
        current_status = get_proxy_status()
        new_status = not current_status
        set_proxy(new_status)
        
        status_text = "ON" if new_status else "OFF"
        message = f"PROXY「{status_text}」"
        icon_path = get_resource_path("on.ico" if new_status else "off.ico")
        
        # 设置 AppID 以确保弹窗能正确显示
        myappid = 'mycompany.myproduct.subproduct.version'
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
        
        # 显示消息并等待一会儿确保消息窗口有时间启动（虽然它是非阻塞的，但进程退出太快可能导致问题）
        show_message(message, icon_path)
        time.sleep(0.5)
        sys.exit(0)

    # 如果是第一个实例，则正常运行
    # 确保在 Windows 下托盘图标能正常显示
    myappid = 'mycompany.myproduct.subproduct.version'
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
    
    setup_tray()