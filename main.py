import os
from pathlib import Path

LINE = "Mum's rendang: simmer past 'done' until the coconut milk breaks and the beef fries dark and glossy in its own chilli-lemongrass oil, steam stinging, while Dad tastes 'for salt' till the rice lands."

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
