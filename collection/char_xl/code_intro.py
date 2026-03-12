from manim import *
from manim import Text
from tsubasa_studio.utils import TS

FONT_SIZE_TITLE = 64


class LingCodeIntro(Scene):
    def construct(self):

        text_code_string1 = """{
    "中文名": "心翎",
    "当前状态": "新人vtuber, 欢迎来到我的频道！",
    "目标是": "做免费开源有价值的视频, 抹除互联网的边境线！",
    "擅长的事": "组合各种免费工具实现有趣的功能",
    "其他的话": [
        "1. 想要5000关注! 能解锁直播软件的更多功能！",
        "2. 当前工具人代播调试设备中......"
    ]
}
"""
        c_intro = Code(
            code_string="""print("Hello World!",
      "我是'心翎'，可以叫我翎酱!",
      "梦想是————抹除互联网的边境线!")
""",
            background="window",
            formatter_style="monokai",
            background_config={"stroke_color": "maroon"},
            language="python",
            # font="Consolas",
            # background_stroke_width=0,
        )
        # t_title = Text(
        #     "我叫翎(Ling)\n\n我想致力于抹除互联网的边境线",
        #     t2c={"翎": BLUE, "(Ling)": GREEN, "互联网": ORANGE, "边境线": YELLOW},
        #     font="Microsoft YaHei",
        # ).to_edge(RIGHT)
        self.add(c_intro)
        # self.play(Create(c_intro))
