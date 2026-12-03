#! python 3
"""Build the modular JIEJING Grasshopper source document."""

from pathlib import Path

import Grasshopper
import RhinoCodePluginGH
import System
import System.Drawing


ROOT = Path(__file__).resolve().parent
TARGET = ROOT / "JIEJING_Component.ghx"

RECIPE_CHOICES = [
    ("Round Cell Morph / 圆转四瓣", "round_cell_morph"),
    ("Staggered Triangles / 交错三角形", "portrait_triangles"),
    ("Six Petals / 六瓣共享节点", "six_petals"),
    ("Fish Scale / 鱼鳞层叠", "fish_scale_cascade"),
    ("Willow Curves / 柳条曲格", "willow_curves"),
    ("Tangent Round Cells / 圆孔曲菱", "tangent_round_cells"),
    ("Stepped Fret / 对称阶梯回纹", "stepped_fret"),
    ("Lotus Roundel / 莲瓣圆窗", "lotus_roundel"),
    (None, "contour_view"),  # Reserved ID for existing Grasshopper files.
    ("Herringbone / 交错长孔编织", "herringbone_screen"),
    ("Octagon Square / 八角套方", "octagon_square"),
    ("Plum Blossom / 五瓣梅花孔", "plum_blossom_screen"),
    ("Nested Waves / 三层海水波", "nested_waves"),
    ("Ice Crack / 冰裂", "ice_crack"),
]
SHAPE_CHOICES = [
    ("Ellipse / 椭圆", "ellipse"), ("Circle / 圆", "circle"),
    ("Hexagon / 六角", "hexagon"), ("Octagon / 八角", "octagon"),
    ("Clipped Rect / 切角矩形", "clipped_rect"),
    ("Begonia / 海棠", "begonia"), ("Plum / 梅花", "plum"),
    ("Ruyi / 如意", "ruyi"), ("Fan / 扇面", "fan"),
    ("Gourd / 葫芦", "gourd"),
]


def signature(parameters):
    return '''#! python 3
import Grasshopper
import Rhino
class MyComponent(Grasshopper.Kernel.GH_ScriptInstance):
    def RunScript(self, %s):
        return None
''' % parameters


SPECS = [
    {
        "id": "288b5e22-dccb-41ca-b5c4-65573f55e3b2",
        "name": "JIEJING Quick Generate", "nick": "Quick",
        "icon": "quick",
        "source": ROOT / "gh_plugin_core.py", "output": "Curves",
        "signature": "window: Rhino.Geometry.Curve, recipe: str, field_override: str, focus_x_shift: float, focus_y_shift: float, composition_amount: float, borrowed_view_shape: str, borrowed_view_curve: Rhino.Geometry.Curve, image_path: str, image_mode: str, density: float, line_weight: float, frame_weight: float, image_strength: float, polarity: str",
        "required": {"window"},
        "defaults": {"recipe": "round_cell_morph", "field_override": "recipe",
                     "focus_x_shift": 0.0, "focus_y_shift": 0.0,
                     "composition_amount": 1.0, "borrowed_view_shape": "ellipse",
                     "image_path": "", "image_mode": "portrait", "density": 1.0,
                     "line_weight": 1.0, "frame_weight": 1.0,
                     "image_strength": 1.0, "polarity": "material"},
        "choices": {"recipe": [(label, key) for label, key in RECIPE_CHOICES if label is not None],
                    "field_override": [("Pattern / 不借景", "recipe"),
                                       ("Borrowed View / 借景", "borrowed")],
                    "borrowed_view_shape": SHAPE_CHOICES,
                    "image_mode": [("Silhouette / 轮廓", "silhouette"),
                                   ("Portrait / 肖像细节", "portrait"),
                                   ("Hybrid / 混合", "hybrid")],
                    "polarity": [("Material / 图像控制材料", "material"),
                                 ("Opening / 图像控制开口", "opening")]},
        "description": "One-component beginner workflow. Generates fabrication curves and exports a preview. / 单组件入门流程，生成切割曲线和预览。",
    },
    {
        "id": "f32d3510-9b23-4c50-a6c7-97501e6cb701",
        "name": "JIEJING Window", "nick": "Window",
        "icon": "window",
        "source": ROOT / "components" / "gh_window.py", "output": "Window",
        "signature": "Window: Rhino.Geometry.Curve", "required": {"Window"},
        "description": "Validate a closed planar window boundary in millimetres. / 验证以毫米为单位的闭合平面窗框。",
    },
    {
        "id": "bb870c01-77ee-4979-b497-4bfde3cc486b",
        "name": "JIEJING Pattern", "nick": "Pattern",
        "icon": "pattern",
        "source": ROOT / "components" / "gh_pattern.py", "output": "Pattern",
        "signature": "Recipe: int, Density: float, LineWeight: float, FrameWeight: float",
        "required": set(),
        "defaults": {"Recipe": 0, "Density": 1.0,
                     "LineWeight": 1.0, "FrameWeight": 1.0},
        "choices": {"Recipe": [(label, index) for index, (label, _) in enumerate(RECIPE_CHOICES) if label is not None]},
        "description": "Choose a curated lattice recipe and fabrication proportions. / 选择窗格纹样，调整疏密和杆件比例。",
    },
    {
        "id": "57c17e75-77fa-46f9-a06e-c3a29c5a5eb8",
        "name": "JIEJING Borrowed View", "nick": "BorrowedView",
        "icon": "borrowed",
        "source": ROOT / "components" / "gh_borrowed_view.py", "output": "BorrowedView",
        "signature": "Enabled: bool, Shape: int, Guide: Rhino.Geometry.Curve, XShift: float, YShift: float, Amount: float",
        "required": set(),
        "defaults": {"Enabled": False, "Shape": 0, "XShift": 0.0,
                     "YShift": 0.0, "Amount": 1.0},
        "choices": {"Shape": [(label, index) for index, (label, _) in enumerate(SHAPE_CHOICES)]},
        "description": "Add an optional classical borrowed-view opening or a custom closed guide. / 用内置形状或自定义闭合曲线添加借景开口。",
    },
    {
        "id": "217767aa-0215-4d19-b627-5a03d5f6ed3b",
        "name": "JIEJING Image Field", "nick": "ImageField",
        "icon": "image",
        "source": ROOT / "components" / "gh_image_field.py", "output": "ImageField",
        "signature": "ImagePath: str, Mode: int, Strength: float, Polarity: int",
        "required": set(),
        "defaults": {"ImagePath": "", "Mode": 1, "Strength": 1.0,
                     "Polarity": 0},
        "choices": {"Mode": [("Silhouette / 轮廓", 0),
                              ("Portrait / 肖像细节", 1),
                              ("Hybrid / 混合", 2)],
                    "Polarity": [("Material / 图像控制材料", 0),
                                 ("Opening / 图像控制开口", 1)]},
        "description": "Optional non-AI image field for portraits, pets, silhouettes, and cartoons. / 用照片明暗或轮廓控制窗格孔洞。",
    },
    {
        "id": "85e46f83-57ef-45a9-8afe-64fbf3ca924c",
        "name": "JIEJING Compose", "nick": "Compose",
        "icon": "compose",
        "source": ROOT / "components" / "gh_compose.py", "output": "Curves",
        "signature": "Window: Rhino.Geometry.Curve, Pattern: object, BorrowedView: object, ImageField: object",
        "required": {"Window", "Pattern"},
        "description": "Compose window, pattern, borrowed view, and image field into closed fabrication curves. / 将窗框、纹样、借景和图像场合成为闭合切割曲线。",
    },
    {
        "id": "b7ab5ec8-cc98-47b1-9616-f04c5230c276",
        "name": "JIEJING Material Preview", "nick": "Preview",
        "icon": "preview",
        "source": ROOT / "components" / "gh_preview.py", "output": "Material",
        "signature": "Curves: list[Rhino.Geometry.Curve]", "required": {"Curves"},
        "list_inputs": {"Curves"},
        "description": "Create black material regions from closed cut contours for visual checking. / 从闭合轮廓生成材料区域供检查。",
    },
    {
        "id": "d69da97d-46b0-4608-9a40-dfbd6b77ea80",
        "name": "JIEJING Export", "nick": "Export",
        "icon": "export",
        "source": ROOT / "components" / "gh_export.py", "output": "Folder",
        "signature": "Curves: list[Rhino.Geometry.Curve], Folder: str, Name: str, Trigger: bool",
        "required": {"Curves"},
        "list_inputs": {"Curves"},
        "defaults": {"Folder": "",
                     "Name": "jiejing_panel", "Trigger": False},
        "description": "Export closed curves as 1:1 millimetre DXF, SVG, and PDF files. / 按 1:1 毫米比例导出 DXF、SVG 和 PDF。",
    },
]


PORT_DESCRIPTIONS = {
    "window": "Window boundary / 闭合窗框",
    "recipe": "Lattice recipe / 纹样配方",
    "field_override": "Pattern or borrowed-view mode / 普通纹样或借景模式",
    "focus_x_shift": "Horizontal opening offset / 开口水平偏移",
    "focus_y_shift": "Vertical opening offset / 开口垂直偏移",
    "composition_amount": "Opening size / 开口大小",
    "borrowed_view_shape": "Opening shape / 借景形状",
    "borrowed_view_curve": "Custom closed opening guide / 自定义闭合开口曲线",
    "image_path": "Optional JPG or PNG file path / 可选 JPG 或 PNG 文件路径",
    "image_mode": "Image field mode / 图像模式",
    "density": "Pattern density / 纹样密度",
    "line_weight": "Lattice bar weight / 杆件宽度",
    "frame_weight": "Frame weight / 边框宽度",
    "image_strength": "Image influence from 0 to 1 / 图像强度（0 到 1）",
    "polarity": "Image controls material or openings / 图像控制材料或开口",
    "Enabled": "Enable the borrowed view / 启用借景",
    "Shape": "Opening shape / 借景形状",
    "Guide": "Custom closed opening guide / 自定义闭合开口曲线",
    "XShift": "Horizontal opening offset / 开口水平偏移",
    "YShift": "Vertical opening offset / 开口垂直偏移",
    "Amount": "Opening size / 开口大小",
    "Window": "Closed planar window boundary / 闭合平面窗框",
    "BorrowedView": "Optional borrowed-view settings / 可选借景设置",
    "ImageField": "Optional image field settings / 可选图像场设置",
    "Pattern": "Lattice pattern settings / 纹样设置",
    "ImagePath": "Optional JPG or PNG file path / 可选 JPG 或 PNG 文件路径",
    "Mode": "Image field mode / 图像模式",
    "Strength": "Image influence from 0 to 1 / 图像强度（0 到 1）",
    "Curves": "Closed cutting contours / 闭合切割轮廓",
    "Folder": "Output folder / 输出文件夹",
    "Name": "Output file name / 输出文件名",
    "Trigger": "Turn on to export / 开启以导出",
    "Recipe": "Lattice recipe / 纹样配方",
    "Density": "Pattern density / 纹样密度",
    "LineWeight": "Lattice bar weight / 杆件宽度",
    "FrameWeight": "Frame weight / 边框宽度",
    "Polarity": "Image controls material or openings / 图像控制材料或开口"
}

document = Grasshopper.Kernel.GH_Document()
for index, spec in enumerate(SPECS):
    source = spec["source"].read_text(encoding="utf-8")
    icon = System.Drawing.Bitmap(str(ROOT / "icons" / (spec["icon"] + "_light.png")))
    component = RhinoCodePluginGH.Components.Python3Component.Create(
        spec["name"], source, icon, False)
    component.NewInstanceGuid(System.Guid(spec["id"]))
    component.Name = spec["name"]
    component.NickName = spec["nick"]
    component.Description = spec["description"]

    if index == 0:
        # The legacy all-in-one source uses a separate parameter template to
        # avoid Rhino 8 staging its longer script with damaged indentation.
        parameter_template = RhinoCodePluginGH.Components.Python3Component.Create(
            spec["name"] + " Parameters", signature(spec["signature"]))
        parameter_template.SetParametersFromScript()
        parameter_template.CopyParameters()
        component.PasteParameters()
    else:
        # Thin modular sources can safely let RhinoCode bind their own
        # signatures. This keeps the compiled ScriptInstance and parameter
        # marshaling metadata in sync.
        component.SetParametersFromScript()

    # Parameter discovery resets the component artwork to the Python language
    # icon in Rhino 8.35. Apply the JIEJING icon only after the script and its
    # parameters have finished binding so the project publisher serializes it.
    component.SetIcon(icon)
    component.SetIconOverride(icon)

    for param in component.Params.Input:
        param.Description = PORT_DESCRIPTIONS[str(param.Name)]
        param.Optional = str(param.Name) not in spec.get("required", set())
        if str(param.Name) in spec.get("list_inputs", set()):
            param.Access = Grasshopper.Kernel.GH_ParamAccess.list
        if hasattr(param, "AddNamedValue"):
            for label, value in spec.get("choices", {}).get(str(param.Name), []):
                param.AddNamedValue(label, value)
        if str(param.Name) in spec.get("defaults", {}):
            value = spec["defaults"][str(param.Name)]
            if isinstance(value, bool):
                goo = Grasshopper.Kernel.Types.GH_Boolean(value)
            elif isinstance(value, (int, float)):
                goo = Grasshopper.Kernel.Types.GH_Number(float(value))
            else:
                goo = Grasshopper.Kernel.Types.GH_String(str(value))
            param.PersistentData.Append(goo)
    if len(component.Params.Output) > 1:
        output = component.Params.Output[1]
        output.Name = spec["output"]
        output.NickName = spec["output"]
        output.Description = spec["description"]

    component.CreateAttributes()
    component.Attributes.Pivot = System.Drawing.PointF(
        120 + (index % 4) * 260, 100 + (index // 4) * 220)
    document.AddObject(component, False)

io = Grasshopper.Kernel.GH_DocumentIO()
io.Document = document
saved = io.SaveQuiet(str(TARGET))
print("JIEJING MODULAR COMPONENTS", saved, len(SPECS), TARGET)
