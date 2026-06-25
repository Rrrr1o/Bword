# 导入图形界面库
import tkinter as tk
from tkinter import messagebox

# 1. 创建主窗口
window = tk.Tk()
window.title("字体加粗器")    # 窗口标题
window.geometry("420x320")   # 窗口尺寸 宽x高

# 2. 标题文字
title_label = tk.Label(
    window,
    text="中文字体加粗器1.0",
    font=("微软雅黑", 18)
)
title_label.pack(pady=30)  # 垂直外边距

# 3. 单行输入框
input_entry = tk.Entry(window, width=35, font=("微软雅黑", 12))
input_entry.pack(pady=10)

result_label = tk.Label(
    window,
    text="",
    font=("微软雅黑", 25),
    fg="#0066cc"
)
result_label.pack(pady=15)

# 按钮点击函数
def submit_action():
    content = input_entry.get().strip()
    if not content:
        # 输入为空时，界面显示提示文字
        result_label.config(text="请输入内容！", fg="red")
    else:
        # 有内容，展示输入的文字
        result_label.config(text=f"{content}粗", fg="#0066cc")

# 按钮
submit_btn = tk.Button(
    window,
    text="确认提交",
    command=submit_action,
    bg="#1677ff",
    fg="white",
    font=("微软雅黑", 12)
)
submit_btn.pack(pady=10)

# 底部提示
tip_label = tk.Label(window, text="结果直接显示在上方蓝色文字处", fg="#777")
tip_label.pack(pady=20)

# 界面循环
window.mainloop()