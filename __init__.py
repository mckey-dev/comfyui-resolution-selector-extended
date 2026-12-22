"""Resolution Selector Extended for ComfyUI.

A drop-in companion to ComfyUI's built-in Resolution Selector with the
standard ratios plus 4:5, 5:4, 5:7, 7:5, 5:8, 8:5, 1:2, 2:1 and 9:21.
The built-in node is left untouched, so ComfyUI updates do not overwrite
these extra choices.
"""

from __future__ import annotations

import math

from typing_extensions import override

from comfy_api.latest import ComfyExtension, io


# Keep every label in the same "W:H (Name)" form as the built-in node.
# The leading ratio is also what the resolution preview widget reads.
ASPECT_RATIOS: dict[str, tuple[int, int]] = {
    "9:21 (Portrait Ultrawide)": (9, 21),
    "1:2 (Portrait Univisium)": (1, 2),
    "5:8 (Portrait Widescreen Monitor)": (5, 8),
    "9:16 (Portrait Widescreen)": (9, 16),
    "2:3 (Portrait Photo)": (2, 3),
    "5:7 (Portrait Print)": (5, 7),
    "3:4 (Portrait Standard)": (3, 4),
    "4:5 (Portrait Large Format)": (4, 5),
    "1:1 (Square)": (1, 1),
    "5:4 (Large Format)": (5, 4),
    "4:3 (Standard)": (4, 3),
    "7:5 (Print)": (7, 5),
    "3:2 (Photo)": (3, 2),
    "8:5 (Widescreen Monitor)": (8, 5),
    "16:9 (Widescreen)": (16, 9),
    "2:1 (Univisium)": (2, 1),
    "21:9 (Ultrawide)": (21, 9),
}


class ResolutionSelectorExtended(io.ComfyNode):
    """Calculate width and height from aspect ratio and megapixel target."""

    @classmethod
    def define_schema(cls):
        return io.Schema(
            node_id="ResolutionSelectorExtended",
            display_name="Resolution Selector Extended",
            category="utilities",
            search_aliases=[
                "Resolution Selector",
                "aspect ratio",
                "resolution",
                "解像度セレクター",
            ],
            description=(
                "Calculate width and height from aspect ratio and megapixel "
                "target. Includes the built-in Resolution Selector ratios "
                "plus 4:5, 5:4, 5:7, 7:5, 5:8, 8:5, 1:2, 2:1 and 9:21."
            ),
            inputs=[
                io.Combo.Input(
                    "aspect_ratio",
                    options=list(ASPECT_RATIOS),
                    default="1:1 (Square)",
                    tooltip="The aspect ratio for the output dimensions.",
                ),
                io.Float.Input(
                    "megapixels",
                    default=1.0,
                    min=0.1,
                    max=16.0,
                    step=0.01,
                    tooltip=(
                        "Target total megapixels. "
                        "1.0 MP ≈ 1024x1024 for square."
                    ),
                ),
                io.ResolutionPreview.Input(
                    "preview",
                    tooltip="Live preview of the calculated output resolution.",
                ),
                io.Int.Input(
                    id="multiple",
                    default=8,
                    min=8,
                    max=128,
                    step=4,
                    tooltip=(
                        "Nearest multiple of the result to set the selected "
                        "resolution to."
                    ),
                    advanced=True,
                ),
            ],
            outputs=[
                io.Int.Output(
                    "width",
                    tooltip=(
                        "Calculated width in pixels multiplied by the "
                        "selected multiple."
                    ),
                ),
                io.Int.Output(
                    "height",
                    tooltip=(
                        "Calculated height in pixels multiplied by the "
                        "selected multiple."
                    ),
                ),
            ],
        )

    @classmethod
    def execute(
        cls,
        aspect_ratio: str,
        megapixels: float,
        multiple: int,
        preview=None,
    ) -> io.NodeOutput:
        w_ratio, h_ratio = ASPECT_RATIOS[aspect_ratio]
        total_pixels = megapixels * 1024 * 1024
        scale = math.sqrt(total_pixels / (w_ratio * h_ratio))
        width = round(w_ratio * scale / multiple) * multiple
        height = round(h_ratio * scale / multiple) * multiple
        return io.NodeOutput(width, height)


class ResolutionSelectorExtendedExtension(ComfyExtension):
    @override
    async def get_node_list(self) -> list[type[io.ComfyNode]]:
        return [ResolutionSelectorExtended]


async def comfy_entrypoint() -> ResolutionSelectorExtendedExtension:
    return ResolutionSelectorExtendedExtension()
