# Installation

## Rhino 8 / Grasshopper

1. Download and unzip the Rhino 8 ZIP from the [latest JIEJING release](https://github.com/kaitongg-bit/JIEJING-Grasshopper/releases/latest).
2. In Grasshopper, open **File → Special Folders → Components Folder**.
3. Copy `JIEJING.Components.gha` into that folder.
4. Optional: copy the four supplied JIEJING `.ghuser` selectors into Grasshopper's
   UserObjects folder.
5. Restart Rhino and Grasshopper.
6. Confirm that the red **JIEJING** tab appears.

On Windows, if Grasshopper blocks the downloaded GHA, open the file's Properties and
select **Unblock**, then restart Rhino.

## Beginner workflow

Open `JIEJING_Baby_Starter.gh` from the ZIP. The file is already wired and can generate a
traditional lattice without an image.

To add an image:

1. Right-click the **IMAGE FILE** component.
2. Choose **Select one existing file**.
3. Select a JPG or PNG.
4. Choose Silhouette, Portrait Detail, or Hybrid.
5. Adjust Image Strength and Material/Opening polarity.

The Export toggle is deliberately `False` on startup. Inspect the black-and-white
material preview first, then switch Export to `True`. Output is written to
`~/Documents/JIEJING_exports/`.

## 中文安装与入门

1. 从 [GitHub Releases](https://github.com/kaitongg-bit/JIEJING-Grasshopper/releases/latest) 下载 Rhino 8 的 ZIP 安装包并解压。
2. 在 Grasshopper 中打开 **File → Special Folders → Components Folder**（文件 → 特殊文件夹 → 组件文件夹），把 `JIEJING.Components.gha` 放进去。如果有旧版，将旧文件备份到组件文件夹以外。
3. 如需工具栏快捷下拉组件，把包内的四个 `.ghuser` 文件复制到 **User Object Folder**（用户对象文件夹）。
4. 重启 Rhino 和 Grasshopper，确认有 **JIEJING** 标签。打开包内的 `JIEJING_Baby_Starter.gh`，修改窗宽、窗高，选择纹样。入门画布、下拉菜单和插件说明均为中英双语。
5. 如需添加照片，右键 **IMAGE FILE / 右键选择图片**，选 **Select one existing file**，再选 JPG 或 PNG。可调图像模式、强度和材料／开口。
6. 在 Rhino 查看材料预览后，再将 **Export / 导出** 切为 `True`。默认输出位于用户的 `Documents/JIEJING_exports`。

Windows 上遇到 GHA 被阻止时，打开文件属性检查是否有 **Unblock**（解除锁定）选项。也可以把 [AI agent 安装说明](AGENT_INSTALL.md) 交给能访问本机的助手执行。
