from manim import *


class MySceneLayout(Scene):
    def construct(self):
        # self.play(Write(Text("Hello World!")))
        # Create a dot and coordinate label
        dot = Dot(ORIGIN, color=BLUE)
        coord_label = Text("(0.0, 0.0)", font_size=24)
        # coord_label.next_to(dot, UP)

        self.add(dot, coord_label)

        # Define four corners
        corners = [
            UP + LEFT,  # top-left
            UP + RIGHT,  # top-right
            DOWN + RIGHT,  # bottom-right
            DOWN + LEFT,  # bottom-left
        ]

        # Move dot to each corner and update coordinates
        for corner in corners:
            self.play(dot.animate.move_to(corner), run_time=1)
            coord_label.become(
                Text(f"({corner[0]:.1f}, {corner[1]:.1f})", font_size=24)
            )
            # coord_label.next_to(dot, UP)
            self.wait(0.5)
        self.play(dot.animate.to_edge(LEFT), run_time=1)
        self.wait(0.5)
        self.play(dot.animate.to_edge(RIGHT), run_time=1)
        self.play(dot.animate.to_edge(LEFT + UP), run_time=1)
