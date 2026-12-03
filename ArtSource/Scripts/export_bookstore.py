"""将确认稿对齐到咖啡厅的像素网格，导出书店室内外和家具遮挡图集。"""

import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "ArtSource/Drafts/Bookstore/bookstore-inside-outside-v1.png"
OUTPUT = ROOT / "Game/Assets/CityLife/Art/Props/Bookstore/Sprites"
CANVAS = (224, 192)
ATLAS = (160, 96)
SCALE = 4
CROP_TOP = 18
EXTERIOR_DOOR_X = 488
INTERIOR_DOOR_X = 1409

# 从左上角量起。每项记录图集位置、接地点的 Y 和遮挡轮廓。
OCCLUDERS = (
    ("middle_bookshelf", (1, 1), 113, (
        (33, 85), (39, 83), (39, 79), (46, 77), (65, 77), (66, 82),
        (74, 82), (72, 75), (75, 70), (77, 68), (84, 68), (89, 71),
        (91, 75), (91, 81), (89, 84), (99, 84), (101, 88), (101, 112),
        (99, 113), (33, 113),
    )),
    ("new_arrivals", (73, 1), 148, (
        (34, 125), (37, 123), (38, 119), (42, 117), (53, 117), (56, 119),
        (57, 123), (92, 123), (94, 125), (94, 146), (92, 148), (35, 148),
        (33, 146), (33, 128),
    )),
    ("checkout_counter", (137, 1), 151, (
        (129, 111), (130, 110), (145, 110), (146, 111), (147, 149),
        (146, 150), (129, 150),
    )),
    ("reading_chair", (1, 51), 103, (
        (159, 82), (162, 79), (164, 75), (170, 70), (177, 71), (183, 72),
        (185, 74), (185, 78), (187, 80), (187, 96), (183, 100),
        (179, 102), (173, 102), (159, 99), (158, 96), (158, 84),
    )),
    ("reading_table", (33, 51), 98, (
        (146, 82), (147, 82), (148, 79), (153, 79), (155, 80), (155, 83),
        (158, 84), (160, 87), (159, 91), (157, 93), (157, 97), (155, 98),
        (153, 96), (153, 92), (149, 92), (149, 97), (146, 97), (146, 91),
        (145, 89), (145, 85),
    )),
    ("reading_lamp", (51, 51), 93, (
        (186, 61), (188, 59), (190, 59), (192, 61), (195, 65), (195, 70),
        (193, 72), (190, 73), (190, 86), (193, 87), (194, 89), (193, 92),
        (186, 92), (184, 90), (184, 88), (187, 86), (187, 73),
        (183, 72), (182, 69), (183, 65),
    )),
)


def align_view(source, door_x):
    """用门的中心线与门廊底边配准两张图，再按整数四倍缩回 16 PPU 网格。"""
    width, height = CANVAS
    half_width = width * SCALE // 2
    bounds = (door_x - half_width, CROP_TOP, door_x + half_width, CROP_TOP + height * SCALE)
    view = source.crop(bounds).resize(CANVAS, Image.Resampling.NEAREST)
    alpha = view.getchannel("A").point(lambda value: 255 if value >= 128 else 0)
    # 去掉源图透明边缘上零星的低不透明度像素。
    aligned = Image.new("RGBA", CANVAS)
    aligned.paste(view, mask=alpha)
    aligned.putalpha(alpha)
    return aligned


def export_occluders(interior):
    """复用底图的原始像素，只把需要盖住角色的家具轮廓另存为切片。"""
    atlas = Image.new("RGBA", ATLAS)
    sprites = []
    for name, (atlas_x, atlas_y), contact_y, outline in OCCLUDERS:
        silhouette = Image.new("L", CANVAS)
        ImageDraw.Draw(silhouette).polygon(outline, fill=255)
        left, top, right, bottom = silhouette.getbbox()
        bounds = (left, top, right, bottom)
        width, height = right - left, bottom - top
        atlas.paste(interior.crop(bounds), (atlas_x, atlas_y), silhouette.crop(bounds))
        sprites.append({
            "name": name,
            "rect": [atlas_x, ATLAS[1] - atlas_y - height, width, height],
            "anchor": [(left + right) / 2, contact_y],
            "pivot": [0.5, (bottom - contact_y) / height],
        })
    return atlas, sprites


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--layout", type=Path, help="输出供 Unity 导入使用的切片坐标 JSON")
    args = parser.parse_args()
    with Image.open(SOURCE) as source:
        exterior = align_view(source, EXTERIOR_DOOR_X)
        interior = align_view(source, INTERIOR_DOOR_X)

    atlas, sprites = export_occluders(interior)
    args.output.mkdir(parents=True, exist_ok=True)
    exterior.save(args.output / "bookstore_exterior.png")
    interior.save(args.output / "bookstore_interior.png")
    atlas.save(args.output / "bookstore_furniture.png")
    if args.layout:
        args.layout.write_text(json.dumps({"sprites": sprites}, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

