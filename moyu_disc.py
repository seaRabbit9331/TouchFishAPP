"""摸鱼小圆盘

屏幕上会随机出现一个黄色半透明小圆盘。左键点击它，它会跳到另一个随机位置。
右键圆盘（或按 Esc）退出。

用法：
    python moyu_disc.py
    pythonw moyu_disc.py   （无控制台窗口）
"""

import random
import tkinter as tk

# 圆盘尺寸与外观
SIZE = 76            # 透明窗口边长
RADIUS = 33          # 圆盘半径
COLOR_KEY = "#010101"  # 作为透明色键的背景色
DISK_FILL = "#FFD83B"
DISK_EDGE = "#FFB300"
GLOW_FILL = "#FFF2A0"
ALPHA = 0.78         # 整体半透明度


class MoyuDisc:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("摸鱼小圆盘")
        self.root.overrideredirect(True)          # 去掉标题栏和边框
        self.root.attributes("-topmost", True)    # 总在最前
        self.root.attributes("-alpha", ALPHA)     # 半透明
        self.root.attributes("-transparentcolor", COLOR_KEY)  # 方框四角透明
        self.root.configure(bg=COLOR_KEY)

        self.screen_w = self.root.winfo_screenwidth()
        self.screen_h = self.root.winfo_screenheight()

        self.canvas = tk.Canvas(
            self.root,
            width=SIZE,
            height=SIZE,
            bg=COLOR_KEY,
            highlightthickness=0,
            bd=0,
        )
        self.canvas.pack()

        c = SIZE / 2
        # 外圈
        self.canvas.create_oval(
            c - RADIUS, c - RADIUS, c + RADIUS, c + RADIUS,
            fill=DISK_FILL, outline=DISK_EDGE, width=2,
        )
        # 左上高光，让它看起来像个圆盘而不是色块
        self.highlight = self.canvas.create_oval(
            c - RADIUS * 0.58, c - RADIUS * 0.64,
            c - RADIUS * 0.12, c - RADIUS * 0.18,
            fill=GLOW_FILL, outline="",
        )

        self.canvas.bind("<Button-1>", self.on_left_click)
        self.root.bind("<Button-3>", self.quit)
        self.root.bind("<Escape>", self.quit)
        self.canvas.bind("<Button-3>", self.quit)

        self.clicks = 0
        self.pos = None
        self.root.geometry(f"{SIZE}x{SIZE}")
        self.move_to_random()
        print("摸鱼圆盘已启动：左键点击圆盘，右键或 Esc 退出。")

    def random_pos(self, avoid=None):
        max_x = max(0, self.screen_w - SIZE)
        max_y = max(0, self.screen_h - SIZE)
        for _ in range(30):
            x = random.randint(0, max_x)
            y = random.randint(0, max_y)
            if avoid is None:
                return x, y
            dx = x - avoid[0]
            dy = y - avoid[1]
            if dx * dx + dy * dy > 160 * 160:  # 别跳得太近，让动作明显一点
                return x, y
        return x, y

    def move_to_random(self):
        self.pos = self.random_pos(self.pos)
        self.root.geometry(f"{SIZE}x{SIZE}+{self.pos[0]}+{self.pos[1]}")
        self.root.lift()

    def on_left_click(self, _event=None):
        self.clicks += 1
        print(f"点击次数：{self.clicks}")
        self.move_to_random()

    def quit(self, _event=None):
        self.root.destroy()

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    MoyuDisc().run()
