from manim import *
from manim import Text
from tsubasa_studio.utils import TS

FONT_SIZE_TITLE = 64


class LingHelloWorld(Scene):
    def construct(self):
        char_img = (
            ImageMobject("../../public/Ling.tmp.v2.todo.png").set_width(5).to_edge(DL)
        )
        print(Text("").font_list)
        t_title = Text(
            "我叫翎(Ling)\n\n我想致力于抹除互联网的边境线",
            t2c={"翎": BLUE, "(Ling)": GREEN, "互联网": ORANGE, "边境线": YELLOW},
            font="Microsoft YaHei",
        ).to_edge(RIGHT)
        self.add(char_img)
        self.play(Create(t_title))
        # Group = ()
