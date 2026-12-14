import os

TEXT = (
"Template: [PRODUCT] centered on [SURFACE]; background: seamless [BG COLOR] sweep; lighting: one large softbox 45° front-left, white fill card right, soft contact shadow; angle: three-quarter view, camera 30° above product center, product dead center; lens: 85mm f/8, fully sharp; style: clean studio e-commerce, no props, no text.\n"
"Example: Matte black 300ml ceramic mug centered on brushed steel; background: seamless warm-grey sweep; lighting: one large softbox 45° front-left, white fill card right, soft contact shadow; angle: three-quarter view, camera 30° above product center, product dead center; lens: 85mm f/8, fully sharp; style: clean studio e-commerce, no props, no text."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
path = os.path.join(out_dir, "entry.txt")
os.makedirs(out_dir, exist_ok=True)
open(path, "w", encoding="utf-8").write(TEXT)
