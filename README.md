# 指尖开花 • Finger Bloom

手指沿 iPad 滑过，枯木上的 110 朵浅紫色花从左向右依次绽放。

[观看合成预览](./Finger-Bloom-Preview.mp4) · [下载全部工程文件](https://github.com/mikelmiller113-oss/finger-bloom-blender/archive/refs/heads/main.zip)

| 第 30 帧 · 枯木 | 第 80 帧 · 52 朵开始绽放 | 第 130 帧 · 110 朵全开 |
|:---:|:---:|:---:|
| ![枯木](Preview-030.png) | ![开花中](Preview-080.png) | ![盛开](Preview-130.png) |

## 打开动画

1. 下载整个仓库并解压，保留 `Finger-Bloom.blend` 和 `Finger-Plate.mov` 在同一文件夹。
2. 用 Blender 5.3 打开 `Finger-Bloom.blend`，选择场景「03 · 指尖引导开花」。
3. 将时间线移到第 130 帧，按 F12 查看合成效果。回到第 30 帧后按空格播放，可检查开花节奏。

合成镜头共 160 帧，帧率约 29.97 fps。底片与预览为 480 × 272。MOV 只包含实拍背景，MP4 包含花枝和开花动画。

## 编辑与复用

- `Sakura3D.blend` 是独立的花枝模型，包含环绕相机和展示台。打开它可以直接编辑网格和材质。
- `Finger-Bloom.blend` 已完成动画绑定。空物体 `Finger_Trigger` 在第 30 至 130 帧沿弧线移动，每朵花的父物体都有独立的缩放关键帧，依次取 0、1.1 和 1.0。
- `Finger-Bloom.py` 是可选的绑定脚本。若要从头绑定，请将原始模型、MOV 底片和脚本复制到一个新文件夹，打开模型，在 Blender 文本编辑器中运行脚本。脚本会另存动画工程，遇到同名文件会停止。
