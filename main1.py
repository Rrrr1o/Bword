# 导入图形界面库
import tkinter as tk
from tkinter import messagebox

# 1. 创建主窗口
window = tk.Tk()
window.title("电量查看器")    # 窗口标题
window.geometry("420x320")   # 窗口尺寸 宽x高

# 2. 标题文字
title_label = tk.Label(
    window,
    text="点击下方按钮查看电脑电量",
    font=("微软雅黑", 18)
)
title_label.pack(pady=35)  # 垂直外边距

# 4. 按钮点击触发的函数
def submit_action():
  messagebox.showinfo("电脑电量", "有电")

# 5. 创建按钮
submit_btn = tk.Button(
    window,
    text="点击查询",
    command=submit_action,
    bg="#1677ff",
    fg="white",
    font=("微软雅黑", 12)
)
submit_btn.pack(pady=20)

# 启动界面循环（必须写，否则窗口一闪而过）
window.mainloop()