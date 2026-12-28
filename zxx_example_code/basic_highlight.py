"""
单场比赛集锦基础示例 / Basic single-match highlight example.

运行前请将 WORK_DIR、视频/音频文件名及字体路径替换为本地实际路径。
"""

from zxx import Highlight
import zxx.options as options

# 1. 工作目录（视频、BGM、相对路径字体、默认输出目录均基于此路径）
WORK_DIR = r"D:\videos\match_2026"


def setup_options() -> None:
    """配置全局路径、队名、字幕和比分牌样式。"""
    options.SetPath(WORK_DIR)
    options.SetMatchInfo(home="信心社", away="友队")

    # 字幕样式（font 可传绝对路径，也可传相对 WORK_DIR 的文件名）
    options.SetCaptionStyle(
        font=r"C:\Windows\Fonts\simkai.ttf",
        fontsize=100,  # 基准对应 1920 像素宽视频，其他分辨率自动按比例缩放
        color="white",
        position="bottom",
        relative=False,
        background="#00000080",  # 带透明度的圆角矩形背景；设为 None 表示无背景
        margin=16,
        vertical_adj=0,
    )

    # 比分牌样式（默认使用自带六边形底图，可通过 board_color 改色）
    # font_file 会与 WORK_DIR 拼接，请把字体文件放到 WORK_DIR 下，或传绝对路径
    options.SetScoreBoardStyle(
        image=None,
        board_color="#ffccccff",
        font_file="华文新魏.ttf",
        color="black",
        width_factor=0.25,
        position=("left", "top"),
        relative=False,
        fontsize_factor=0.8,
    )


def build_basic_highlight() -> Highlight:
    """截取比赛片段、更新比分、添加 BGM、预览帧并导出。"""
    setup_options()

    hl = (
        Highlight()
        .use("match.mp4")
        .show_score(True)
        .show_caption(True)
        .set_score(0, 0)
        # 开场片段：从片头到第 4 秒，并添加字幕
        .take(["", "00:00:04", "开场哨响！"])
        # 进球片段：同时叠加淡入淡出特效，并刷新比分
        .set_score(1, 0)
        .take(
            [
                "00:05:12.5",
                "00:05:24",
                "远射破门！",
                {"fadein": 0.3, "fadeout": 0.3},
            ]
        )
        # 一次性从同一视频文件截取多个片段
        .take(
            ["00:18:02", "00:18:10", "精彩扑救"],
            ["00:32:10", "00:32:18", "门前补射偏出"],
        )
        # 先整体消音，再替换音轨为背景音乐（add_bgm 会直接覆盖原视频音轨）
        .silence()
        # 注意：当前源码中 repeat > 1 时每次迭代会将音频翻倍（实际倍数为 2^(repeat - 1)），
        # repeat=2 表示重复为原长度的 2 倍。mode="cut" 需保证音乐总时长不短于视频。
        .add_bgm("bgm.mp3", select=["00:30", ""], repeat=2, mode="cut")
        # 导出指定时刻单帧，便于快速检查字幕、比分牌位置与色彩
        .preview_frame("check_first.png")
        .preview_frame("check_mid.png", t="00:00:06")
        .preview_frame("check_end.png", t="second_last")
        # 打印当前集锦总时长
        .print_duration()
        # 先导出小体积预览版确认剪辑点，再导出高清版
        .export("highlight_preview.mp4", mode="preview")
        .export("highlight_hd.mp4", mode="hd")
    )
    return hl


if __name__ == "__main__":
    build_basic_highlight()
