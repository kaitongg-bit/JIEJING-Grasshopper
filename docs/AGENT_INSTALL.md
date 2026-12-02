# Install JIEJING for Rhino 8

Install JIEJING when the user asks to set it up. A working installation has a visible JIEJING tab in Grasshopper and opens the Baby Starter with a default lattice preview.

1. Verify that Rhino 8 and Grasshopper are available on the computer. Download the `JIEJING_Rhino8_*.zip` asset from the [official release](https://github.com/kaitongg-bit/JIEJING-Grasshopper/releases/latest) and extract it locally. Use the compiled `JIEJING.Components.gha` and `JIEJING_Baby_Starter.gh` from that same ZIP.
2. In Grasshopper, use **File → Special Folders → Components Folder** to find the active folder. Copy `JIEJING.Components.gha` into it. If an older JIEJING GHA is present, keep a backup outside the Components folder so Grasshopper loads just one copy. On Windows, see the [manual guide](INSTALL.md) if Grasshopper reports that the file is blocked.
3. For the optional selector shortcuts, use **File → Special Folders → User Object Folder** and copy the four supplied JIEJING `.ghuser` files there. The Baby Starter already has the selectors needed for its default workflow.
4. Save any open work before restarting Rhino 8. Reopen Grasshopper, check for the **JIEJING** tab, then open the extracted Baby Starter. Leave `IMAGE FILE` unset for the first check and leave the export toggle set to `False`. Verify that the definition solves and the lattice appears in Rhino.
5. If the user wants to try image-driven patterns, right-click **IMAGE FILE**, choose **Select one existing file**, and select the included `cat3-input.png`. Adjust **Image Strength** to compare the results.

Report the installed version, where the GHA and Starter are saved, and what you verified in Rhino. If Rhino cannot be opened or the preview cannot be checked, report the last completed step and the exact blocker.
