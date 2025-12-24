import PyInstaller.__main__
import os
import shutil

def build():
    # 清理旧的构建文件
    for folder in ['build', 'dist']:
        if os.path.exists(folder):
            shutil.rmtree(folder)

    # 打包参数
    params = [
        'proxy_toggle.py',
        '--onefile',             # 打包成单个文件
        '--noconsole',           # 运行时不显示控制台窗口
        '--icon=on.ico',         # 设置 EXE 文件的默认图标
        '--add-data=on.ico;.',   # 将图标文件打包进 EXE (Windows 下使用 ; 分隔)
        '--add-data=off.ico;.',
        '--clean',               # 清理临时文件
        '--name=proxy_toggle'         # 设置生成的文件名为“proxy_toggle.exe”
    ]
    
    PyInstaller.__main__.run(params)

if __name__ == "__main__":
    build()