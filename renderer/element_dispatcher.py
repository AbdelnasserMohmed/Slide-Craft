from .text_renderer import render_text
from .image_renderer import render_image
from .shape_renderer import render_shape

RENDERERS = {
    "text": render_text,
    "image": render_image,
    "shape": render_shape,
}


def render_elements(slide, elements):
    for el in sorted(elements, key=lambda e: e.z_index):
        try:
            RENDERERS[el.type](slide, el)
        except Exception as e:
            # Log error but continue with other elements
            print(f"[WARN] Failed to render {el.type} element: {e}")
            continue
