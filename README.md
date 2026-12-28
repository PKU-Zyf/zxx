# zxx

* 为北京大学信心社（原政信社、政信信）女足开发的 Python 库，主要用于剪辑比赛集锦。 / A Python package developed for “Xin-Xin-She” (formerly “Zheng-Xin-She” and “Zheng-Xin-Xin”) Women’s Football Team at Peking University, mainly used for producing game highlights.
* 点击[此处](https://github.com/PKU-Zyf/zxx)前往 `zxx` 的 GitHub 主页。您可以在 [`zxx_example_code`](zxx_example_code/) 文件夹查看示例代码。 / Click [here](https://github.com/PKU-Zyf/zxx) to go to the GitHub homepage of `zxx`. You can check example code in the [`zxx_example_code`](zxx_example_code/) folder.
* 点击[此处](https://pypi.org/project/zxx)前往 `zxx` 的 PyPI 主页。 / Click [here](https://pypi.org/project/zxx) to go to the PyPI homepage of `zxx`.
* 安装 / To install: `pip install zxx`.
* 更新 / To update: `pip install --upgrade zxx` / `pip install -U zxx`.
* 随着 `zxx` 库依赖的 `moviepy` 库的版本大更，现在**无需**预先安装 ImageMagick，也可正常使用。 / With a major update of the `moviepy` library, which the `zxx` library depends on, it is now **unnecessary** to install ImageMagick in advance.

## 快速上手 Quick Start

### 环境与安装 / Requirements & Installation

* Python >= 3.10（见 `setup.cfg`）。
* 安装命令：`pip install zxx`（升级：`pip install -U zxx`）。
* 无需预先安装 ImageMagick（自 1.2.0 起已适配 `moviepy` 2.x）。
* 依赖说明：`setup.cfg` 当前未声明 `install_requires`。实际运行时依赖 `moviepy`（2.x 接口）、`Pillow` 和 `numpy`；启用比分牌（`show_score(True)`）时，因 `tools.add_txt_to_img_center()` 函数顶部无条件 `import cv2`，即使使用默认比分牌底图也需安装 `opencv-python`。如环境未自动装齐，可手动安装：

```bash
pip install moviepy Pillow numpy opencv-python
```

### 最小示例 / Minimal Example

将工作目录、视频文件名、背景音乐及字体路径替换为您本地的实际文件后即可运行。更多完整示例见 [`zxx_example_code/`](zxx_example_code/)（含 [`basic_highlight.py`](zxx_example_code/basic_highlight.py) 与 [`advanced_usage.py`](zxx_example_code/advanced_usage.py)）。

```python
from zxx import Highlight
import zxx.options as options

# 1. 设置工作目录与比赛信息 / Set working directory and match info
options.SetPath(r"D:\videos\match_2026")
options.SetMatchInfo(home="信心社", away="友队")

# 2. 设置字幕与比分牌样式 / Configure caption and scoreboard styles
options.SetCaptionStyle(
    font=r"C:\Windows\Fonts\simkai.ttf",  # 支持绝对路径或相对工作目录路径
    fontsize=100,
    color="white",
    position="bottom",
    background="#00000080",
    margin=16,
)
options.SetScoreBoardStyle(
    board_color="#ffccccff",
    font_file="华文新魏.ttf",  # 需放在工作目录下，或传入字体绝对路径
    color="black",
    width_factor=0.25,
    position=("left", "top"),
    fontsize_factor=0.8,
)

# 3. 链式剪辑、预览并导出 / Build highlight, preview frame, and export
(
    Highlight()
    .use("match.mp4")
    .show_score(True)
    .show_caption(True)
    .set_score(0, 0)
    .take(["00:00:00", "00:00:05", "开场哨响！"])
    .set_score(1, 0)
    .take(["00:05:12.5", "00:05:24", "远射破门！", {"fadein": 0.3, "fadeout": 0.3}])
    .silence()
    .add_bgm("bgm.mp3", select=["00:30", ""], repeat=1, mode="cut")
    .preview_frame("check_01.png", t="00:00:06")
    .print_duration()
    .export("highlight_preview.mp4", mode="preview")
)
```

## 核心用法速查 Usage Guide

### 1. 全局配置 `zxx.options`

建议通过 `Set*` / `Get*` 函数读写全局配置，而不是直接修改模块变量。

| 函数 / Function | 说明 / Description |
| :--- | :--- |
| `SetPath(path)` / `GetPath()` | 设置 / 读取默认工作目录（绝对路径），默认值 `"D:\\"` |
| `SetMatchInfo(**kwargs)` / `GetMatchInfo(para=None)` | 设置 / 读取主客队信息；不传 `para` 返回整个字典 |
| `SetCaptionStyle(**kwargs)` / `GetCaptionStyle(para=None)` | 设置 / 读取字幕样式；不传 `para` 返回整个字典 |
| `SetScoreBoardStyle(**kwargs)` / `GetScoreBoardStyle(para=None)` | 设置 / 读取比分牌样式；不传 `para` 返回整个字典 |
| `AllFonts(print_list=True)` | 已弃用，仅打印提示并返回 `None` |

> 注：`SetMatchInfo`、`SetCaptionStyle`、`SetScoreBoardStyle` 内部均直接调用字典 `.update(kwargs)`，请核对参数名拼写；未使用的键不会生效，也不会报错。

#### `SetMatchInfo` 参数与实际默认值

| 参数 | 源码实际默认值 | 说明 |
| :--- | :--- | :--- |
| `home` | `"政信社"` | 主队名称（显示在比分牌左侧） |
| `away` | `"友队"` | 客队名称（显示在比分牌右侧；注：源码 docstring 误写为 `""`，实际默认值为 `"友队"`） |

#### `SetCaptionStyle` 参数与默认值

| 参数 | 默认值 | 说明 |
| :--- | :--- | :--- |
| `font` | `"C:\\Windows\\Fonts\\simkai.ttf"` | 字体文件路径（绝对路径，或相对于 `SetPath()` 工作目录的路径） |
| `fontsize` | `100` | 基准字号，实际会按 `fontsize / 1920 * 视频宽度` 缩放 |
| `color` | `"white"` | 字体颜色，支持 Pillow 色彩名、十六进制（如 `"#00ff00"`）或 RGB/RGBA 元组 |
| `position` | `"bottom"` | 传给 `moviepy` `with_position()`，如 `"bottom"`、`("center", "top")`、`(45, 150)`、`(0.4, 0.7)` 或函数 `lambda t: ...` |
| `relative` | `False` | 是否将 `position` 解释为相对坐标（传给 `with_position(..., relative=...)`） |
| `background` | `None` | 圆角矩形字幕背景色，建议用带透明度的 RGBA（如 `"#00000080"` 或 `(0, 0, 0, 128)`）；`None` 表示无背景 |
| `margin` | `0` | 字幕文字与背景框边缘的像素间距（仅 `background` 不为 `None` 时生效） |
| `vertical_adj` | `0` | 文字相对背景框的垂直微调像素数，正值向上、负值向下（仅 `background` 不为 `None` 时生效） |

#### `SetScoreBoardStyle` 参数与默认值

| 参数 | 默认值 | 说明 |
| :--- | :--- | :--- |
| `image` | `None` | 自定义比分牌底图文件名（相对工作目录），设置后会覆盖默认六边形底图；小写 `.png` 需为带 Alpha 通道的 RGBA 四通道图片，其他后缀（如 `.jpg`）需为三通道图片 |
| `board_color` | `"#ffccccff"` | 默认比分牌底图颜色 |
| `font_file` | `"华文新魏.ttf"` | 比分牌字体文件，通过 `os.path.join(GetPath(), font_file)` 解析 |
| `color` | `"black"` | 比分文字颜色，支持 Pillow 色彩名、十六进制或 RGB/RGBA 元组 |
| `width_factor` | `0.25` | 比分牌宽度占视频宽度的比例（注：该参数属于 `SetScoreBoardStyle`） |
| `position` | `("left", "top")` | 传给 `moviepy` `with_position()` |
| `relative` | `False` | 是否将 `position` 解释为相对坐标 |
| `fontsize_factor` | `0.8` | 文字边界框最多占底图宽高的比例（`0 < fontsize_factor <= 1`；过小的值可能导致取整后字号为 `0`，触发 Pillow `ValueError`） |

### 2. `Highlight` 常用方法速查

| 方法签名 | 返回值 | 说明 |
| :--- | :--- | :--- |
| `Highlight(contents=None)` | `Highlight` | 新建集锦实例；一般不传 `contents` |
| `use(filename, folder=None)` | `self` | 指定后续 `take()` 使用的源视频；`folder=None` 时使用工作目录 |
| `take(*args)` | `self` | 从当前源视频截取 1 个或多个片段并追加到集锦末尾 |
| `show_score(show=True)` | `self` | 控制后续 `take()` 是否叠加比分牌（初始为 `False`） |
| `show_caption(show=True)` | `self` | 控制后续 `take()` 是否显示字幕（初始为 `True`；设为 `False` 会忽略传入的字幕） |
| `set_score(home, away)` | `self` | 更新当前比分（主队在前） |
| `change_match_info(home="", away="")` | `self` | 中途更新主客队队名（仅修改非空项），适合制作多场比赛合集 |
| `silence()` | `self` | 将当前已拼好的集锦整体消音 |
| `add_bgm(filename, folder=None, select=[], repeat=1, mode="cut")` | `self` | 替换集锦音轨为背景音乐；`mode` 可选 `"cut"` 或 `"change_music_speed"`（其他值会抛异常） |
| `preview_frame(filename, t=0, folder=None)` | `self` | 导出指定时刻单帧图片；`t` 支持秒数、`(m, s)` / `(h, m, s)` 元组、时间字符串、`"last"`、`"second_last"`（拼接视频推荐优先用 `"second_last"`） |
| `print_duration()` | `self` | 打印当前集锦时长（格式如 `01:23.456`） |
| `export(filename, folder=None, mode="hd", threads=None)` | `self` | 导出集锦视频；`threads` 默认 `None`（不指定多线程） |
| `duration()` | `str` | 返回当前集锦时长字符串（需已有片段） |
| `contents()` | `VideoClip \| None` | 返回底层 `moviepy` 视频对象 |
| `source_file()` | `File \| None` | 返回当前通过 `use()` 指定的 `zxx.File` 对象 |
| `score()` | `tuple` | 返回当前比分 `(home, away)` |

### 3. `Highlight.take()` 的传参形式

不传参数时直接追加当前源视频完整内容；传入参数时，每个参数必须是一个含 **1 至 4 个元素** 的 `list`（超过 4 个会抛异常），可一次传入多个片段 `list`。

| 形式 | 示例 | 含义 |
| :--- | :--- | :--- |
| 无参数 | `.take()` | 原样追加整个当前源视频 |
| `(a)` 1 个字符串 | `.take(["精彩解说"])` | 整段视频 + 字幕 |
| `(b)` 1 个字典 | `.take([{"speed": 0.5, "fadein": 0.2}])` | 整段视频 + 特效 |
| `(c)` 2 个字符串 | `.take(["00:06", "00:20"])`、`.take(["", "00:20"])`、`.take(["00:06", ""])` | 仅截取时间范围（`""` 表示片头或片尾） |
| `(d)` 字幕 + 特效 | `.take(["精彩解说", {"speed": 0.5, "fadein": 0.2}])` | 整段视频 + 字幕 + 特效 |
| `(e)` 时间 + 字幕 / 特效 | `.take(["00:06", "00:20", "精彩解说"])`、`.take(["00:06", "", {"speed": 0.5}])` | 截取时间范围，并添加字幕或特效 |
| `(f)` 时间 + 字幕 + 特效 | `.take(["00:06", "00:20", "精彩解说", {"speed": 0.5, "fadein": 0.2}])` | 截取时间范围 + 字幕 + 特效 |

### 4. `take()` 特效参数速查（`zxx.tools.add_effects()`）

`take()` 中的特效字典会展开传给 `zxx.tools.add_effects(clip, **effects)`（注：源码 `take()` docstring 中误写为 `zxx.tools.effects()`，实际函数名为 `add_effects()`）。

| 键名 | 类型 | 默认值 | 说明 |
| :--- | :--- | :--- | :--- |
| `speed` | `float` | `1` | 播放速度倍数；**`speed != 1` 时不可同时指定非 `None` 的 `duration`** |
| `duration` | `float \| None` | `None` | 变速后的目标时长（秒）；**`speed != 1` 时不可同时指定非 `None` 的 `duration`** |
| `silence` | `bool` | `False` | 是否消去该片段声音 |
| `lum` | `float` | `0` | 亮度增减值（常用范围约 `-127` 到 `127`） |
| `contrast` | `float` | `0` | 对比度调整值（常用范围约 `-1` 到 `1`） |
| `fadein` | `float` | `0` | 淡入持续秒数（在变速之后生效） |
| `fadeout` | `float` | `0` | 淡出持续秒数（在变速之后生效） |
| `crop` | `tuple[float, float, float, float] \| None` | `None` | 相对坐标裁切 `(x1, y1, x2, y2)`，取值 `0`–`1`；可能改变长宽比 |
| `crop_abs` | `tuple[int, int, int, int] \| None` | `None` | 像素坐标裁切 `(x1, y1, x2, y2)`，左上角为 `(0, 0)`；可能改变长宽比 |
| `crop_keep_ratio` | `tuple[float, float, float] \| None` | `None` | 相对坐标等比裁切 `(x1, y1, x2)`，`y2` 按原比例自动计算 |
| `crop_keep_ratio_abs` | `tuple[int, int, int] \| None` | `None` | 像素坐标等比裁切 `(x1, y1, x2)`，`y2` 按原比例自动计算 |

> 互斥与顺序说明：
> 1. `speed != 1` 时不可同时指定非 `None` 的 `duration`。
> 2. `crop`、`crop_abs`、`crop_keep_ratio`、`crop_keep_ratio_abs` **最多只能指定一个**；裁切后会放大回片段原分辨率，`crop_keep_ratio*` 自动算出的 `y2` 若超出画面高度会抛异常。
> 3. 执行顺序：`lum`/`contrast` → `speed`/`duration` → `fadein`/`fadeout` → `silence` → `crop*`，且全部在叠加字幕与比分牌之前完成。

### 5. `Highlight.export()` 导出模式

| `mode` | 实际导出参数 | 建议后缀与用途 |
| :--- | :--- | :--- |
| `"preview"` | `fps=24, preset="ultrafast", bitrate="1000k"` | `.mp4`，快速预览剪辑效果，文件小 |
| `"hd"`（默认） | `codec="libx264", bitrate="20000k"` | `.mp4`，日常高清发布 |
| `"DJI Action 4"` | `fps=59.94, codec="libx264", bitrate="100000k"` | `.mp4`，匹配大疆 Action 4 高码率高帧率 |
| `"lossless"` | `codec="png", bitrate="20000k"` | `.avi`，体积很大，一般不推荐 |

> 注：传入上述 4 种以外的 `mode` 字符串时，当前代码不会写出视频文件，也不会抛异常（仍会打印“视频已导出至 ...”），请确保拼写一致。

### 6. 单独使用 `zxx.File`

如果只需要截取单个片段而不走 `Highlight` 流程，可以直接使用 `zxx.File`：

```python
import os

from zxx import File
import zxx.options as options

options.SetPath(r"D:\videos\match_2026")
f = File("match.mp4")  # 也可传第二个参数 folder=r"..."
clip = f.select("00:05:10", "00:05:25")  # 返回 moviepy VideoClip；不可传空字符串 ""
clip.write_videofile(os.path.join(options.GetPath(), "goal_clip.mp4"))
```

### 7. 常见排坑 / Tips & Pitfalls

* **字体路径**：
  * 字幕字体 `SetCaptionStyle(font=...)` 在 Windows 下含 `:` 的绝对路径直接使用，相对路径会与 `SetPath()` 拼接（POSIX 绝对路径经 `os.path.join` 也会保留绝对路径）。
  * 比分牌字体 `SetScoreBoardStyle(font_file=...)` 默认为 `"华文新魏.ttf"`，源码会调用 `os.path.join(GetPath(), font_file)`，请将对应 `.ttf`/`.otf` 字体文件放到工作目录下，或传入绝对路径。
* **时间戳格式**：支持 `"HH:MM:SS.ms"`、`"MM:SS.ms"`、`"SS.ms"`（如 `"01:03:05.35"`、`"05:12"`、`"15.5"`）。`""`（空字符串）仅在 `Highlight.take()` 与 `Highlight.add_bgm(select=[...])` 中表示片头/片尾；`File.select()` 必须传入具体起止时间。
* **BGM 替换、长度与 `repeat` 倍数**：
  * `add_bgm()` 使用 `with_audio()` **直接替换**原视频音轨，不会与现场声混音。
  * `mode="cut"` 会执行 `subclipped(0, video_duration)`，若背景音乐总时长短于视频时长会报错；可截取更长音频、重复音频，或改用 `mode="change_music_speed"`（注意变速可能变调）。
  * 当前源码实现中，`repeat > 1` 会循环执行 `audio_clip = concatenate_audioclips([audio_clip, audio_clip])` 共 `repeat - 1` 次，因此实际重复次数为 `2^(repeat - 1)`（`repeat=2` 得 2 倍，`repeat=3` 得 4 倍，`repeat=4` 得 8 倍）。
* **比分牌依赖与自定义底图**：`tools.add_txt_to_img_center()` 顶部无条件 `import cv2`，因此只要启用 `show_score(True)`（含默认底图）就需安装 `opencv-python`；使用 `SetScoreBoardStyle(image=...)` 自定义底图时，源码按 `filename[-3:] == "png"` 区分通道：小写 `.png` 后缀需为带 Alpha 通道的 **RGBA 四通道图片**（普通 3 通道 RGB PNG 会触发解包异常），其他后缀（如 `.jpg`）需为三通道图片。
* **分辨率统一与尾帧预览**：追加不同分辨率的片段时，`Highlight` 会自动缩放新片段以匹配首个片段尺寸；`preview_frame(..., t="last")` 直接传入视频总时长 `duration`，在 MoviePy 2.x 拼接视频上可能触发结束时间边界 `IndexError`，推荐优先使用 `t="second_last"`（或比总时长略小的时刻）。

## 更新日志 Update Logs

* 1.3.0 (2026-02-17)
  * 增加导出指定帧的 `Highlight.preview_frame()`。 / Added the ability to export specified frames via `Highlight.preview_frame()`.
  * 为 `Highlight.take()` 方法增加了裁切（放大）视频指定区域的参数 `crop` `crop_abs` `crop_keep_ratio` 和 `crop_keep_ratio_abs`。 / Introduced parameters `crop`, `crop_abs`, `crop_keep_ratio`, and `crop_keep_ratio_abs` to `Highlight.take()` for cropping (zooming in on) a specific area of the video.
  * 增加比分牌位置和字体高度的设置 `options.SetScoreBoardStyle(position=("left", "top"), relative=False, fontsize_factor=0.8)`。 / Added scoreboard positioning and font height settings via `options.SetScoreBoardStyle(position=("left", "top"), relative=False, fontsize_factor=0.8)`.
  * 改进 `Highlight.print_duration()` 的输出格式。 / Improved the output format of `Highlight.print_duration()`.
  * 设计了默认的比分牌样式，并可以通过 `options.SetScoreBoardStyle(board_color = "#ffccccff")` 修改比分牌颜色。 / Designed a default scoreboard style, with customizable color via `options.SetScoreBoardStyle(board_color="#ffccccff")`.
  * 增加了字幕背景设置 `options.SetCaptionStyle(background=None, margin=0, vertical_adj=0)`。 / Added caption background settings via `options.SetCaptionStyle(background=None, margin=0, vertical_adj=0)`.
  * 增加了全局控制是否显示字幕的方法 `Highlight.show_caption()`。 / Introduced global control for caption visibility via `Highlight.show_caption()`.
  * 加快了导出速度，当视频同时显示比分牌和字幕时，导出时间缩减为原来的一半左右。 / Export speed has been Optimized. When both scoreboard and captions are displayed, export time is reduced to approximately half of the former.
* 1.2.0 (2025-08-01)
  * 由于 `moviepy` 库版本大更至 `2.x`： / Due to the major update of the `moviepy` library to version `2.x`:
    * 不再需要预先安装 ImageMagick 了。 / Pre-installation of ImageMagick is no longer required.
    * 弃用 `tools.AllFonts()` 方法。 / The `tools.AllFonts()` method has been deprecated.
    * 全面修改了其他相关代码。 /  Other related code has been completely modified.
  * 统一比分牌和字幕的字体指定方式，兼容绝对路径和相对路径。 / Unified the font specification methods for scoreboards and subtitles, compatible with both absolute and relative paths.
  * 优化 `print_duration()` 的输出格式。 / Optimized the output format of `print_duration()`.
  * 修复视频变速时音频不同步问题。 / Fixed audio desynchronization issues during video speed adjustment.
  * 增加设置比分牌宽度的选项 `SetCaptionStyle(width_factor=0.25)` / Added an option to set the scoreboard width: `SetCaptionStyle(width_factor=0.25)`
  * 修改 "DJI Action 4" 导出选项帧率为 59.94（原来是 60）。 / Changed the "DJI Action 4" export frame rate from 60 to 59.94.
* 1.0.1 (2024-10-23)
  * 修改了一些文字错误，增加了示例代码。 / Fixed some typos and added example code.
* 1.0.0 (2024-10-23)
  * 修复了一些 bug，简化了使用逻辑，添加了详细的文档字符串（使用说明）。 / Fixed some bugs, simplified the usage, and added detailed docstrings.
* 1.1.0 (2025-07-30)
  * 增加了修改主客队信息的`change_match_info()`方法。 / Add `change_match_info()` method.
  * 增加了多线程导出集锦的选项。 / Add multi-threading exporting option.
* 0.2.0 (2023-04-03)
  * 全面修改运行逻辑。 / An entire modification.
* 0.1.0 (2022-11-07)
  * 第一次正式发布。 / The first release.
