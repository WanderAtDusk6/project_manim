---
description: "自用文档，待整理"
---

# Manim 类使用规范文档



## 1. 概述

本文档旨在规范 Manim Community 版本（0.19+）中各类的使用方法，替代过时的 API 调用，确保代码的可维护性和兼容性。

## 2. 基础导入

### 正确导入
```python
from manim import *
```

### 避免使用
```python
# 过时：manimlib
from manimlib import *

# 不推荐：部分导入（可能遗漏依赖）
from manim import Scene, Text
```

## 3. 常用类的正确使用

### 3.1 Scene 类

**正确用法**：
```python
class MyScene(Scene):
    def construct(self):
        # 动画代码
        pass
```

**运行命令**：
```powershell
manim render file.py MyScene
```

### 3.2 Text 类

**正确用法**：
```python
# 基本文本
text = Text("Hello World", font_size=24)

# 带颜色的文本
text = Text("Hello", color=BLUE, font_size=24)

# 多色文本
text = Text("Hello World", t2c={"Hello": RED, "World": BLUE})

# 中文字体
text = Text("你好世界", font="SimHei", font_size=24)
```

**避免使用**：
```python
# 过时：size 参数
text = Text("Hello", size=1)  # 改为 font_size

# 过时：font 参数格式
text = Text("Hello", font='simsun')  # 改为 "SimHei"
```

### 3.3 Tex 类

**正确用法**：
```python
# 基本公式
formula = Tex(r"E = mc^2", font_size=24)

# 带颜色的公式
formula = Tex(r"E = mc^2", color=GREEN, font_size=24)

# 多部分公式
formula = Tex(r"a^2 + b^2 = c^2")

# 同余式（避免使用过时的命令）
module = Tex(r"13 \equiv 1 \pmod{3}")
```

**避免使用**：
```python
# 过时：\divisionsymbol
tex = Tex(r"\divisionsymbol")  # 改为 \div

# 过时：\bmod 格式
tex = Tex(r"13 \equiv 1 \bmod 3")  # 改为 \pmod{3}
```

### 3.4 VGroup 类

**正确用法**：
```python
# 创建组
vg = VGroup(text1, text2, text3)

# 排列元素
vg.arrange(DOWN, buff=0.5)

# 添加元素
vg.add(text4)

# 移除元素
vg.remove(text1)
```

### 3.5 Line 类

**正确用法**：
```python
# 两点之间的线
line = Line(LEFT, RIGHT)

# 设置起点和终点
line.put_start_and_end_on(LEFT * 2, RIGHT * 2)

# 带颜色和粗细的线
line = Line(LEFT, RIGHT, color=RED, stroke_width=2)
```

### 3.6 Arrow 类

**正确用法**：
```python
# 基本箭头
arrow = Arrow(LEFT, RIGHT)

# 带颜色和粗细的箭头
arrow = Arrow(LEFT, RIGHT, color=BLUE, stroke_width=2)

# 自定义箭头样式
arrow = Arrow(LEFT, RIGHT, tip_length=0.2, max_tip_length_to_length_ratio=0.1)
```

### 3.7 Graph 类

**正确用法**：
```python
# 创建基本图
vertices = [1, 2, 3]
edges = [(1, 2), (2, 3)]
graph = Graph(vertices, edges, layout="circular", labels=True)
self.play(Create(graph))

# 动态添加节点和边
new_vertices = [4, 5]
new_edges = [(3, 4), (4, 5)]
graph.add_vertices(*new_vertices)
graph.add_edges(*new_edges)

# 创建新添加的节点和边的动画
new_vertex_mobjects = [graph.vertices[v] for v in new_vertices]
new_edge_mobjects = [graph.edges[e] for e in new_edges]
self.play(
    Create(VGroup(*new_vertex_mobjects, *new_edge_mobjects))
)

# 切换布局
self.play(graph.animate.change_layout("tree", root_vertex=1))

# 带标签的图
graph = Graph(
    vertices=[1, 2, 3, 4],
    edges=[(1, 2), (2, 3), (3, 4), (4, 1)],
    layout="circular",
    labels=True,
    vertex_config={
        "radius": 0.3,
        "color": BLUE,
        "stroke_width": 3
    },
    edge_config={
        "stroke_width": 2,
        "color": WHITE
    }
)
```

**避免使用**：
```python
# 过时：add_vertices 和 add_edges 的 animation 参数
self.play(
    graph.add_vertices(*new_vertices, animation=Create),  # 错误
    graph.add_edges(*new_edges, animation=Create)       # 错误
)

# 正确做法：先添加节点和边，再创建动画
graph.add_vertices(*new_vertices)
graph.add_edges(*new_edges)
new_vertex_mobjects = [graph.vertices[v] for v in new_vertices]
new_edge_mobjects = [graph.edges[e] for e in new_edges]
self.play(Create(VGroup(*new_vertex_mobjects, *new_edge_mobjects)))
```

**常用布局**：
- `"circular"`：圆形布局
- `"tree"`：树形布局（需要指定 root_vertex）
- `"kamada_kawai"`：Kamada-Kawai 布局
- `"spring"`：弹簧布局
- `"random"`：随机布局

## 4. 动画方法

### 4.1 基本动画

**正确用法**：
```python
# 写入动画
self.play(Write(text))

# 淡入淡出
self.play(FadeIn(text))
self.play(FadeOut(text))

# 生长动画
self.play(GrowFromCenter(text))

# 变换动画
self.play(Transform(text1, text2))

# 指示动画
self.play(Indicate(text))
```

### 4.2 动画控制

**正确用法**：
```python
# 动画时间
self.play(Write(text), run_time=2)

# 动画速度
self.play(Write(text), rate_func=linear)
self.play(Write(text), rate_func=smooth)

# 并行动画
self.play(
    Write(text1),
    FadeIn(text2),
    run_time=1.5
)
```

**避免使用**：
```python
# 过时：ShowCreationThenDestructionAround
self.play(ShowCreationThenDestructionAround(obj))  # 改为 ShowPassingFlashAround

# 过时：ApplyMethod
self.play(ApplyMethod(obj.shift, RIGHT))  # 改为 obj.animate.shift
```

### 4.3 新的动画语法

**正确用法**：
```python
# 位置动画
self.play(text.animate.shift(RIGHT))

# 缩放动画
self.play(text.animate.scale(2))

# 旋转动画
self.play(text.animate.rotate(PI/2))

# 颜色动画
self.play(text.animate.set_color(RED))

# 组合动画
self.play(
    text.animate.shift(RIGHT).scale(1.5).set_color(BLUE)
)
```

## 5. 坐标系统

### 5.1 基本坐标

**正确用法**：
```python
# 预设位置
text.shift(UP)          # 上
text.shift(DOWN)        # 下
text.shift(LEFT)        # 左
text.shift(RIGHT)       # 右

# 组合位置
text.shift(UP * 2 + RIGHT * 3)

# 具体坐标
text.shift(np.array([1, 2, 0]))

# 边界对齐
text.align_on_border(LEFT, buff=1)
text.align_to(obj, RIGHT)
```

### 5.2 网格系统

**正确用法**：
```python
# 创建坐标轴
axes = Axes(
    x_range=[-10, 10, 1],
    y_range=[-10, 10, 1],
    axis_config={"include_numbers": True}
)
self.add(axes)

# 绘制函数
graph = axes.plot(lambda x: x**2, color=BLUE)
self.add(graph)
```

## 6. 颜色系统

### 6.1 预设颜色

**正确用法**：
```python
# 基本颜色
text.set_color(RED)
text.set_color(GREEN)
text.set_color(BLUE)
text.set_color(YELLOW)
text.set_color(WHITE)
text.set_color(BLACK)

# 复合颜色
text.set_color(PURPLE)
text.set_color(ORANGE)
text.set_color(PINK)
text.set_color(TEAL)
```

### 6.2 自定义颜色

**正确用法**：
```python
# 十六进制颜色
text.set_color("#FF6B6B")

# RGB 颜色
text.set_color(rgb_to_color([1, 0.5, 0]))

# 渐变颜色
text.set_color_by_gradient(BLUE, PURPLE, RED)
```

## 7. 字体设置

### 7.1 中文字体

**推荐字体**：
- SimHei（黑体）
- Microsoft YaHei（微软雅黑）
- Arial Unicode MS

**使用方法**：
```python
# 中文字体
text = Text("你好世界", font="SimHei", font_size=24)

# 确保字体可用
import matplotlib.font_manager
fonts = [f.name for f in matplotlib.font_manager.fontManager.ttflist]
print("SimHei" in fonts)  # 检查字体是否可用
```

## 8. 代码规范

### 8.1 文件结构

**推荐结构**：
```
project/
├── scenes/           # 动画场景
│   ├── __init__.py
│   ├── scene1.py
│   └── scene2.py
├── utils/            # 工具函数
│   ├── __init__.py
│   └── helpers.py
├── assets/           # 资源文件
│   └── images/
├── main.py           # 主文件
└── pyproject.toml    # 项目配置
```

### 8.2 命名规范

**推荐规范**：
- 类名：PascalCase（如 MyScene, CustomText）
- 函数名：snake_case（如 create_text, animate_objects）
- 变量名：snake_case（如 text1, formula2）
- 常量：ALL_CAPS（如 SCALE_FACTOR, COLOR_SCHEME）

### 8.3 注释规范

**推荐规范**：
```python
# 类注释
class MyScene(Scene):
    """动画场景类
    
    用于展示基本动画效果
    """
    def construct(self):
        # 方法注释
        """构建动画
        
        创建文本并添加动画效果
        """
        # 单行注释
        text = Text("Hello")  # 创建文本
        self.play(Write(text))
```

### 8.4 代码风格

**推荐风格**：
- 每行不超过 80 个字符
- 使用 4 个空格缩进
- 变量赋值对齐
- 空行分隔逻辑块
- 避免过长的函数

## 9. 最佳实践

### 9.1 性能优化

**推荐做法**：
- 复用对象而非重复创建
- 使用 `buff` 参数控制间距
- 合理设置 `run_time` 避免动画过快
- 使用 `wait()` 控制暂停时间

**示例**：
```python
# 优化前
for i in range(5):
    text = Text(f"Step {i}")
    self.play(Write(text))
    self.wait(0.5)

# 优化后
text = Text("Step 0")
self.play(Write(text))
for i in range(1, 5):
    new_text = Text(f"Step {i}")
    self.play(Transform(text, new_text))
    self.wait(0.5)
```

### 9.2 错误处理

**推荐做法**：
- 检查依赖是否安装（FFmpeg, LaTeX）
- 处理中文字体问题
- 避免使用过时的 LaTeX 命令
- 检查文件路径和资源文件

**示例**：
```python
# 检查 FFmpeg
import subprocess

try:
    subprocess.run(["ffmpeg", "-version"], capture_output=True, check=True)
    print("FFmpeg 已安装")
except:
    print("请安装 FFmpeg")

# 检查 LaTeX
if not config["tex_compiler"]:
    print("请安装 LaTeX")
```

### 9.3 调试技巧

**推荐做法**：
- 使用 `self.add()` 直接添加对象
- 使用 `self.wait()` 控制暂停时间
- 使用 `Indicate()` 高亮显示对象
- 使用 `ShowPassingFlashAround()` 展示对象边界

**示例**：
```python
# 调试对象位置
text = Text("Hello")
self.add(text)
self.wait(1)  # 观察位置

# 高亮对象
self.play(Indicate(text))
self.wait(1)

# 展示边界
self.play(ShowPassingFlashAround(text))
self.wait(1)
```

## 10. 依赖管理

### 10.1 安装依赖

**推荐做法**：
- 使用虚拟环境
- 固定依赖版本
- 记录依赖到 pyproject.toml

**示例**：
```toml
# pyproject.toml
[project]
dependencies = [
    "manim>=0.19",
    "numpy>=2.0",
    "matplotlib>=3.8"
]
```

### 10.2 运行环境

**推荐环境**：
- Python 3.11+
- Manim Community 0.19+
- FFmpeg 6.0+
- LaTeX（MiKTeX 或 TeX Live）
- Windows 10/11, macOS, Linux

## 11. 常见问题

### 11.1 LaTeX 编译错误

**解决方案**：
- 安装 MiKTeX 或 TeX Live
- 使用标准 LaTeX 命令
- 避免使用过时的命令
- 检查公式语法

### 11.2 中文字体问题

**解决方案**：
- 使用系统可用的中文字体
- 检查字体名称是否正确
- 安装缺少的中文字体
- 使用 `font` 参数指定字体

### 11.3 FFmpeg 缺失

**解决方案**：
- 安装 FFmpeg
- 添加到系统 PATH
- 验证安装：`ffmpeg -version`
- 重新启动终端

## 12. 总结

本规范文档旨在提供 Manim Community 版本的最佳实践指南，帮助开发者避免常见错误，提高代码质量和可维护性。

### 核心原则
1. **使用最新 API**：避免过时的参数和命令
2. **遵循规范**：保持代码风格一致
3. **注重性能**：优化动画和资源使用
4. **错误处理**：预见并处理可能的问题
5. **持续学习**：关注 Manim 的更新和变化

通过遵循这些规范，可以创建出更加专业、高效的 Manim 动画作品。