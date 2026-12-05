# douyin-cover-maker

短视频封面生成脚本：从视频帧截图生成竖版封面（1080×1920），大字英文主句 + 一行中文钩子标题，黄白配色、重描边，专为手机信息流里抢眼设计。

## 用法

```bash
pip install Pillow
python3 make_cover_en.py <底图> "<英文主句>" "<中文标题>" <输出 cover.jpg>
```

需要系统装有 Noto Sans CJK Bold 字体（脚本内 FONT 路径可改）。

## 效果

- 底图自动压暗，保证文字可读性
- 英文主句约在画面 38% 高度处，奶油白粗体
- 中文标题在其下方，芥末黄
