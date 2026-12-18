# 摸鱼小圆盘

在 Windows 屏幕上随机出现一个黄色半透明小圆盘，左键点击它就会跳到另一个随机位置。

## 特点

- 纯 Python + tkinter，无需安装第三方依赖
- 圆盘始终置顶、半透明
- 左键点击：圆盘跳到新的随机位置，同时产生一次真实的鼠标点击
- 右键圆盘或按 Esc：退出

## 下载 exe

不想装 Python？直接去 [Releases](https://github.com/seaRabbit9331/TouchFishAPP/releases) 下载 `TouchFish.exe`，双击即可运行（Windows 64 位）。

## 运行

双击 `启动摸鱼.bat`，或者：

```powershell
python moyu_disc.py
```

只想静默运行、不要控制台窗口时：

```powershell
pythonw moyu_disc.py
```

## 自定义

打开 `moyu_disc.py`，顶部的常量可以直接改：

| 常量 | 作用 |
| --- | --- |
| `SIZE` | 窗口边长 |
| `RADIUS` | 圆盘半径 |
| `ALPHA` | 半透明度（0~1） |
| `DISK_FILL` | 圆盘颜色 |

## 自己打包

```powershell
python -m pip install pyinstaller
python -m PyInstaller --noconfirm --clean --onefile --windowed --name TouchFish --icon icon.ico moyu_disc.py
```

生成的 exe 在 `dist/TouchFish.exe`。

## 说明

- 只覆盖主显示器，暂不支持多屏
- 退出也可以用任务管理器结束 `pythonw.exe` 或 `TouchFish.exe`
