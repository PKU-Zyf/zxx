# zxx_example_code

`zxx` 的使用示例代码目录。 / Example scripts for `zxx`.

## 文件说明 / Files

* [`basic_highlight.py`](basic_highlight.py)：单场比赛集锦的完整基础流程（全局路径、队名、字幕与比分牌样式、截取片段、更新比分、添加背景音乐、导出预览帧、快速预览与高清导出）。 / Basic single-match highlight workflow.
* [`advanced_usage.py`](advanced_usage.py)：进阶用法集合，包括 `Highlight.take()` 的全部传参形式、变速/亮度对比度/淡入淡出/裁切特效、`change_match_info()` 多场比赛合集、`show_caption(False)`、`silence()`、`add_bgm(..., mode="change_music_speed")` 以及 `zxx.File` 单独使用。 / Advanced usage examples covering `take()` call forms, effects, multi-match compilation, caption toggling, muting, BGM speed matching, and standalone `zxx.File`.

## 运行前准备 / Setup Before Running

1. **安装环境 / Environment**：Python >= 3.10，安装 `zxx` 及其运行依赖：
   ```bash
   pip install zxx moviepy Pillow numpy opencv-python
   ```
   无需预先安装 ImageMagick。（启用比分牌时，即使使用默认底图，`tools.add_txt_to_img_center()` 也会无条件 `import cv2`，因此建议一并安装 `opencv-python`。）
2. **准备素材 / Media Files**：将脚本中的 `WORK_DIR` 修改为您的本地素材目录，并放入对应的视频、音频文件（如 `match.mp4`、`match2.mp4`、`bgm.mp3` 等），或按实际文件名修改脚本。
3. **准备字体 / Fonts**：
   * 字幕字体 `SetCaptionStyle(font=...)` 默认示例为 `C:\Windows\Fonts\simkai.ttf`（Windows），macOS / Linux 用户请改为本机可用的中文字体路径。
   * 比分牌字体 `SetScoreBoardStyle(font_file=...)` 默认为 `"华文新魏.ttf"`，会与工作目录 `SetPath()` 拼接；请将该字体文件放到工作目录下，或直接传入本机字体的绝对路径。
4. **运行 / Run**：
   ```bash
   python basic_highlight.py
   python advanced_usage.py
   ```
   首次调时间轴时，建议先用 `mode="preview"` 导出小体积预览视频，确认字幕、比分牌位置与剪辑点无误后再改为 `mode="hd"` 正式导出。
