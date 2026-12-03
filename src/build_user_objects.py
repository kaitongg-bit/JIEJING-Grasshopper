#! python 3
"""Create installable JIEJING preset Value List user objects."""

from pathlib import Path

import Grasshopper
import System
import System.Drawing


ROOT = Path(__file__).resolve().parent
PACKAGE_DIR = ROOT / "user_objects"

SELECTORS = [
    {
        "file": "JIEJING_Recipe.ghuser",
        "guid": "7ca564d5-73e1-44c4-a884-c4b34a7ddf01",
        "name": "JIEJING Recipe Selector",
        "nick": "Recipe",
        "description": "Choose one of the curated JIEJING lattice recipes. / 选择一个借景窗格纹样。",
        "icon": "pattern_light.png",
        "items": [
            "Round Cell Morph / 圆转四瓣", "Staggered Triangles / 交错三角形",
            "Six Petals / 六瓣共享节点", "Fish Scale / 鱼鳞层叠",
            "Willow Curves / 柳条曲格", "Tangent Round Cells / 圆孔曲菱",
            "Stepped Fret / 对称阶梯回纹", "Lotus Roundel / 莲瓣圆窗",
            None, "Herringbone / 交错长孔编织",
            "Octagon Square / 八角套方", "Plum Blossom / 五瓣梅花孔",
            "Nested Waves / 三层海水波", "Ice Crack / 冰裂",
        ],
    },
    {
        "file": "JIEJING_ViewShape.ghuser",
        "guid": "b30a2975-fc73-408b-bd7c-dc37796347b1",
        "name": "JIEJING View Shape Selector",
        "nick": "ViewShape",
        "description": "Choose a classical borrowed-view opening shape. / 选择传统借景开口形状。",
        "icon": "borrowed_light.png",
        "items": [
            "Ellipse / 椭圆", "Circle / 圆", "Hexagon / 六角",
            "Octagon / 八角", "Clipped Rect / 切角矩形", "Begonia / 海棠",
            "Plum / 梅花", "Ruyi / 如意", "Fan / 扇面", "Gourd / 葫芦",
        ],
    },
    {
        "file": "JIEJING_ImageMode.ghuser",
        "guid": "2ed91dbb-2b6b-4403-8d83-7d74eb456260",
        "name": "JIEJING Image Mode Selector",
        "nick": "ImageMode",
        "description": "Choose how image information controls the lattice field. / 选择图像控制窗格的方式。",
        "icon": "image_light.png",
        "items": ["Silhouette / 轮廓", "Portrait / 肖像细节", "Hybrid / 混合"],
    },
    {
        "file": "JIEJING_Polarity.ghuser",
        "guid": "407b9c6e-7a51-4a7a-9974-69878de2c9d0",
        "name": "JIEJING Polarity Selector",
        "nick": "Polarity",
        "description": "Choose whether the image controls retained material or openings. / 选择图像控制保留材料还是开口。",
        "icon": "preview_light.png",
        "items": ["Material / 图像控制材料", "Opening / 图像控制开口"],
    },
]


def build_selector(spec, target_dir):
    value_list = Grasshopper.Kernel.Special.GH_ValueList()
    value_list.CreateAttributes()
    value_list.Name = spec["name"]
    value_list.NickName = spec["nick"]
    value_list.Description = spec["description"]
    value_list.Category = "JIEJING"
    value_list.SubCategory = "Selectors"
    value_list.ListMode = Grasshopper.Kernel.Special.GH_ValueListMode.DropDown
    value_list.ListItems.Clear()
    for index, label in enumerate(spec["items"]):
        if label is None:
            continue
        item = Grasshopper.Kernel.Special.GH_ValueListItem(label, str(index))
        item.Selected = index == 0
        value_list.ListItems.Add(item)

    user = Grasshopper.Kernel.GH_UserObject()
    # Guid identifies this reusable preset. BaseGuid must identify the
    # underlying Grasshopper object type; using the preset Guid here makes
    # Grasshopper report "base type is missing" when the toolbar item is used.
    user.Guid = System.Guid(spec["guid"])
    user.BaseGuid = value_list.ComponentGuid
    user.Description = Grasshopper.Kernel.GH_InstanceDescription(
        spec["name"], spec["nick"], spec["description"], "JIEJING", "Selectors")
    user.Exposure = Grasshopper.Kernel.GH_Exposure.primary
    user.Icon = System.Drawing.Bitmap(str(ROOT / "icons" / spec["icon"]))
    user.SetDataFromObject(value_list)
    target_dir.mkdir(parents=True, exist_ok=True)
    user.Path = str(target_dir / spec["file"])
    if not user.SaveToFile():
        raise RuntimeError("Could not save " + user.Path)
    return user.Path


if __name__ == "__main__":
    created = []
    for selector in SELECTORS:
        created.append(build_selector(selector, PACKAGE_DIR))

    print("JIEJING USER OBJECTS", len(created), "files")
    for path in created:
        print(path)
