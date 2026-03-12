from manim import *
from manim import Text
from tsubasa_studio.utils import TS

FONT_SIZE_TITLE = 64


class CollectionName:
    left = Text("互联网", font_size=FONT_SIZE_TITLE)
    right = Text("指南", font_size=FONT_SIZE_TITLE)
    mid_prev = Text("低成本实现", font_size=FONT_SIZE_TITLE, color=YELLOW)
    mid = Text("白嫖", font_size=FONT_SIZE_TITLE, color=RED)
    #         Text(
    #             "· 关于我受够了过时洗稿AI注水与废话分享教程,\n·一气之下决定打造简洁高效且像软件一样持续维护时效性的系列视频这档事",
    #             font_size=24,
    #             t2c={
    #                 "过时洗稿AI注水与废话分享教程": RED,
    #                 "简洁高效且像软件一样持续维护时效性": BLUE,
    #             },
    #         ).next_to(s3, DOWN)


class TitleTransform(Scene):
    def construct(self):
        # from utils.ts import TS
        logo_image = (
            ImageMobject("../../public/logo_v1.jpg").scale(0.15).move_to(LEFT * 3)
        )

        def make_step(left: Mobject, mid: Mobject = None, right: Mobject = None):
            left.next_to(logo_image, RIGHT)
            if mid:
                mid.next_to(left, RIGHT, buff=0.1)
                right.next_to(mid, RIGHT, buff=0.1)
                return VGroup(left, mid, right)
            else:
                right.next_to(left, RIGHT, buff=0.1)
                return VGroup(left, right)

        s1 = make_step(CollectionName.left, None, CollectionName.right)
        s2 = make_step(
            CollectionName.left.copy(),
            CollectionName.mid_prev,
            CollectionName.right.copy(),
        )
        s3 = make_step(
            CollectionName.left.copy(), CollectionName.mid, CollectionName.right.copy()
        )

        self.play(SpinInFromNothing(logo_image, angle=PI * 2), Write(s1), run_time=0.5)
        self.wait(0.5)
        self.play(ReplacementTransform(s1, s2))
        self.wait(0.5)
        self.play(ReplacementTransform(s2, s3))
        self.wait(1.2)
        self.play(
            ReplacementTransform(
                s3,
                TS.DOT,
            ),
            FadeOut(
                logo_image,
                scale=0.1,
                shift=TS.DOT.get_center() - logo_image.get_center(),
            ),
            run_time=0.5,
        )
