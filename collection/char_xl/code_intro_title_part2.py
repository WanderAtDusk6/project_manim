from manim import *
from manim import Text
from tsubasa_studio.utils import TS

FONT_SIZE_TITLE = 64
plan = [
    "1. 修改直播间场景",
    "2. 学习AI视频提示词, 做一个",
]


class LingCodeIntro(Scene):
    def construct(self):

        text_code_string = '''
"""从零开始, 打造AI vtuber"""
        
今日计划 = [
    "1. 凹角色设定",
    "1.1 整理角色剧情",
    "1.2 编写角色视频分镜",
    "2. 学习AI视频提示词, 做一个角色MV",
]
'''
        c_intro = Code(
            code_string=text_code_string,
            background="window",
            formatter_style="monokai",
            background_config={"stroke_color": "maroon"},
            language="python",
            # font="Consolas",
            # background_stroke_width=0,
        )
        c_intro.scale(1.5)  # 调整大小，1.5 为 1.5 倍，根据需要修改
        self.add(c_intro)
