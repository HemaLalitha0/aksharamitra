import os
from typing import Any, Dict, Optional
import streamlit.components.v1 as components

_COMPONENT_DIR = os.path.dirname(os.path.abspath(__file__))
_tracing_component = components.declare_component("akshara_tracing_pad", path=_COMPONENT_DIR)


def render_bidirectional_tracing_pad(
    letter: str,
    stroke_hint: str,
    pad_id: str = "pad1",
    key: Optional[str] = None,
) -> Optional[Dict[str, Any]]:
    """Render the bidirectional HTML5 Canvas tracing pad that returns real stroke coordinates to Python."""
    return _tracing_component(
        letter=letter,
        stroke_hint=stroke_hint,
        pad_id=pad_id,
        key=key or f"ak_bi_pad_{pad_id}_{letter}",
        default=None,
    )
