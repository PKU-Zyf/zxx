"""
进阶用法示例 / Advanced usage examples.

展示内容：
1. Highlight.take() 的全部传参形式（0 参数及 1～4 元素 list）。
2. add_effects() 支持的 11 个特效参数及互斥规则。
3. change_match_info() 制作多场比赛合集、动态开关字幕/比分牌。
4. silence() 与 add_bgm(..., mode="change_music_speed")，以及导出模式说明。
5. 单独使用 zxx.File 截取片段。

运行前请将 WORK_DIR、视频/音频文件名及字体路径替换为本地实际路径。
"""

import os

from zxx import File, Highlight
import zxx.options as options

WORK_DIR = r"D:\videos\season_2026"


def setup_options() -> None:
    """初始化全局配置。"""
    options.SetPath(WORK_DIR)
    options.SetMatchInfo(home="信心社", away="A队")
    options.SetCaptionStyle(
        font=r"C:\Windows\Fonts\simkai.ttf",
        fontsize=96,
        color="white",
        position="bottom",
        background="#00000080",
        margin=14,
        vertical_adj=0,
    )
    options.SetScoreBoardStyle(
        board_color="#ffccccff",
        font_file="华文新魏.ttf",
        color="black",
        width_factor=0.25,
        position=("left", "top"),
        fontsize_factor=0.8,
    )


def take_forms_and_effects_demo() -> Highlight:
    """演示 take() 各种传参形式和全部 11 个特效参数。"""
    setup_options()

    hl = (
        Highlight()
        .use("intro.mp4")
        # 0 个参数：直接追加整段视频
        .take()
        # (a) 1 个字符串：整段视频 + 字幕
        .take(["2026 赛季集锦"])
        # (b) 1 个字典：整段视频 + 特效
        .take([{"fadein": 0.5, "fadeout": 0.5}])
        # (c) 2 个字符串：仅按时间截取（"" 表示片头或片尾）
        .take(["", "00:03"])
        .take(["00:03", ""])
        # (d) 字幕 + 特效：整段视频同时加字幕和特效
        .take(["慢动作回放", {"speed": 0.5, "silence": True}])
        # (e) 时间 + 字幕，或时间 + 特效
        .take(["00:00", "00:04", "第一场集锦"])
        .take(["00:04", "00:08", {"lum": 10, "contrast": 0.15}])
        # (f) 时间 + 字幕 + 特效：指定目标时长 duration（speed != 1 时不可同时指定非 None 的 duration）
        .take(
            [
                "00:08",
                "00:14",
                "压缩至 4 秒",
                {"duration": 4.0, "fadein": 0.2, "fadeout": 0.2},
            ]
        )
        # 裁切特效（4 个 crop 参数最多同时指定 1 个，以下各占一个片段）：
        # 1) 等比相对裁切 (x1, y1, x2)，y2 按原画面比例自动计算
        .take(["00:14", "00:18", "右半区等比放大", {"crop_keep_ratio": (0.5, 0.2, 1.0)}])
        # 2) 等比像素裁切 (x1, y1, x2)（示例假设原视频为 1920x1080）
        .take(["00:18", "00:22", "像素等比放大", {"crop_keep_ratio_abs": (320, 180, 1280)}])
        # 3) 相对矩形裁切 (x1, y1, x2, y2)，注意长宽比不一致时缩放会拉伸画面
        .take(["00:22", "00:25", {"crop": (2 / 3, 1 / 3, 1, 2 / 3)}])
        # 4) 像素矩形裁切 (x1, y1, x2, y2)
        .take(["00:25", "00:28", {"crop_abs": (200, 150, 1400, 825)}])
        .print_duration()
    )
    return hl


def multi_match_demo() -> Highlight:
    """演示多场比赛合集、开关字幕/比分牌、整体消音与变速匹配 BGM。"""
    setup_options()

    hl = (
        Highlight()
        # 第一场比赛：显示比分牌和字幕
        .use("match1.mp4")
        .show_score(True)
        .show_caption(True)
        .set_score(0, 0)
        .take(["00:02:00", "00:02:08", "vs A队 开场"])
        .set_score(1, 0)
        .take(["00:10:15", "00:10:25", "反击得分"])
        # 切换到第二场比赛：更新队名并暂时关闭字幕（传入的字幕文案会被忽略）
        .use("match2.mp4")
        .change_match_info(home="信心社", away="B队")
        .set_score(0, 0)
        .show_caption(False)
        .take(["00:04:10", "00:04:18", "这段字幕不会显示"])
        # 再次开启字幕、关闭比分牌，追加片尾
        .show_score(False)
        .show_caption(True)
        .use("outro.mp4")
        .take(["感谢观看"])
        # 整体消音并按视频时长自动变速 BGM（可能导致音乐变调）
        .silence()
        .add_bgm("bgm.mp3", select=["00:15", "02:15"], repeat=1, mode="change_music_speed")
        # 预览帧（t 支持秒数、元组、时间字符串、"last"、"second_last"）
        # 注意：在 MoviePy 2.x 拼接视频上 t="last"（等于总时长）可能触发结束时间边界 IndexError，
        # 推荐优先使用 t="second_last"（或比总时长略小的时刻）
        .preview_frame("frame_sec.png", t=2.5)
        .preview_frame("frame_tuple.png", t=(0, 8.0))
        .preview_frame("frame_second_last.png", t="second_last")
        .print_duration()
        # 按需选择导出模式："preview" / "hd" / "DJI Action 4" / "lossless"（建议 .avi）
        .export("season_preview.mp4", mode="preview")
        .export("season_hd.mp4", mode="hd")
        .export("season_action4.mp4", mode="DJI Action 4")
        .export("season_lossless.avi", mode="lossless")
    )
    return hl


def standalone_file_demo() -> None:
    """不经 Highlight，单独使用 zxx.File 截取原视频片段。"""
    options.SetPath(WORK_DIR)
    video_file = File("match1.mp4")
    # File.select() 需传入具体起止时间，不支持空字符串 ""
    clip = video_file.select("00:05:10", "00:05:25")
    clip.write_videofile(os.path.join(WORK_DIR, "single_clip.mp4"))


if __name__ == "__main__":
    take_forms_and_effects_demo()
    multi_match_demo()
    standalone_file_demo()
