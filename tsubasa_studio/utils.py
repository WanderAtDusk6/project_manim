# from manim import *
from manim import Dot
from manim import UP, DOWN, LEFT, RIGHT, UL, UR, DL, DR

from manim.utils.color.manim_colors import (
    # --- 灰度阶梯 (用于层级) ---
    WHITE,
    GRAY_A,
    GRAY_B,
    GRAY_C,
    GRAY_D,
    GRAY_E,
    BLACK,
    # --- 状态语义色 (用于功能) ---
    GREEN,
    YELLOW,
    RED,
    ORANGE,
    BLUE,
    TEAL,
    # --- 辅助色 ---
    PURE_RED,
    PURE_GREEN,
    PURE_BLUE,
)

from manim import Text


class Color:
    # --- 层级色彩 (Hierarchy) ---
    H1 = WHITE        # Level 1: 核心标题 (最亮，100% 对比度)
    H2 = GRAY_A       # Level 2: 次级标题 (90% 亮度)
    BODY = GRAY_B     # Level 3: 标准正文 (75% 亮度，阅读舒适)
    CAPTION = GRAY_C  # Level 4: 标注/注释 (50% 亮度，次要信息)
    DISABLED = GRAY_D # Level 5: 禁用/背景 (30% 亮度)
    
    # --- 状态色彩 (Status) ---
    SUCCESS = GREEN   # 成功/正确 (官方绿 #83C167，柔和不刺眼)
    WARNING = YELLOW  # 警告/注意 (官方黄 #F7D96F，清晰醒目)
    DANGER = RED      # 错误/危险 (官方红 #FC6255，比纯红更舒适)
    INFO = TEAL       # 信息/提示 (官方青 #5CD0B3，比蓝色更现代)


class FontSize:
    # 1.5 倍率原则
    # --- 语义化字号定义 (基于 1080p) ---
    # H1: 封面/大结论 (#)
    H1 = 84  # TODO: 其实这个值看上去也很大了
    # H2: 场景标题 (##)
    H2 = 64
    # H3: 小标题/重点 (###)
    H3 = 48
    # P : 标准正文 (Paragraph)
    P = 34
    # SM: 标注/说明 (Small)
    SM = 26
    # XS: 脚注 (Extra Small)
    XS = 18


class TS:
    # --- base config
    COLOR = Color
    FONT_SIZE = FontSize

    # --- componment
    Dot = Dot(radius=0.1, color=BLUE).to_edge(UL)

    @staticmethod
    def TitleBreadcrumb(text: str, level: int = 1) -> Text:

        # currently, l1 only
        return Text(
            text,
            font_size=FontSize.H3,
            # font=TS.FONT_FAMILY,
            # color=color,
            # weight=weight
        )


# =========================
# TODO: 参考 3b1b 配色设计
# THREE_B1B_PALETTE = [
#     BLUE_E,        # 深蓝 (常用于主函数)
#     GREEN_E,       # 深绿 (常用于变换后)
#     RED_E,         # 深红 (常用于对比或错误轨迹)
#     YELLOW_E,      # 深黄/金 (常用于高亮或特殊点)
#     PURPLE_E,      # 深紫 (常用于辅助线或第二函数)
#     TEAL_E,        # 青色 (常用于坐标轴或背景元素)
#     MAROON_E,      # 褐红 (用于区分第三组数据)
#     ORANGE_E,      # 深橙 (用于强调)
# ]
