"""Write the winning Milo animation formula to entry.txt (single gated write)."""

import os
from pathlib import Path

TEXT = """SCENE-LOCKED MILO: 5 shots, 6s each, 24fps, 16:9, seed 42, Kling 2.1, CFG 0.6. Build the lock from one Midjourney v6 character sheet, seed 42. Every shot opens with this CAT LOCK, word for word: 'Milo, small orange tabby, amber eyes, cream belly, faded red scarf, 3/4 view, eye level.' SOUND LOCK, identical in every shot: rain -18dB, lantern hum 220Hz -24dB, soft piano, no dialogue; mix one bed in Reaper, LUFS -14. 1) WIDE rainy street, slow dolly-in, Milo enters frame left. 2) MEDIUM, lantern on cobblestones, pan right as Milo approaches. 3) CLOSE-UP, lantern ignites, warm amber fills frame, rain bokeh. 4) OVER-SHOULDER, Milo shelters under awning, hum swells. 5) WIDE dawn, lantern dims, golden light, slow crane-up. LOOK: teal-blue nights, amber highlights, wet reflections, film grain 12. CHAIN: each shot starts on the previous shot's last frame. GRADE in DaVinci: shadows +8, warm highlights. If the scarf or eyes change, re-roll same seed."""


def main():
    assert 1 <= len(TEXT) <= 1000, "gate: entry.txt must be 1-1000 chars"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
