"""The Frame-Up: write the approved cat image to /output/entry.png."""
import base64
from pathlib import Path

here = Path(__file__).resolve().parent
encoded = (here / "image.b64").read_text().strip()
data = base64.b64decode(encoded, validate=True)
assert data.startswith(b"\x89PNG\r\n\x1a\n"), "image.b64 must decode to a PNG"
assert len(data) <= 1024 * 1024, "entry.png must be at most 1 MiB"
out = Path("/output/entry.png")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_bytes(data)
print(f"wrote {out} ({len(data)} bytes)")
