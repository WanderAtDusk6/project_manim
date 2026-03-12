from manim import *
from manim import config

"""
| 代码 | 含义 | 默认值 (16:9 模式) | 用途 |
| :--- | :--- | :--- | :--- |
| `config.frame_width` | 画面逻辑宽度 | ~14.14 | 计算物体横向位置 |
| `config.frame_height` | 画面逻辑高度 | 8.0 | 计算物体纵向位置 |
| `config.pixel_width` | 像素宽度 | 1920 | 导出高清视频用 |
| `config.pixel_height` | 像素高度 | 1080 | 导出高清视频用 |
| `config.frame_rate` | 帧率 | 30 | 控制动画速度 (dt) |
| `config.background_color` | 背景色 | "#0C0C0C" (深灰) | 修改背景颜色 |


"""


class DisplayFrameDimensions(Scene):
    def construct(self):
        # 1. 获取数据
        w = config.frame_width
        h = config.frame_height

        # 2. 创建文本内容
        # 使用 f-string 格式化，保留两位小数
        info_text = Text(
            f"Frame Width: {w:.2f}\nFrame Height: {h:.2f}\nAspect Ratio: 16:9",
            font_size=36,
            color=YELLOW,
        )

        # 3. 将文本放到屏幕中心
        info_text.move_to(ORIGIN)

        # 4. 添加到场景并播放
        self.add(info_text)

        # 额外演示：画出屏幕边框，让你更直观地看到范围
        border = Rectangle(width=w, height=h, color=WHITE, stroke_width=2)
        self.add(border)

        self.wait(2)
