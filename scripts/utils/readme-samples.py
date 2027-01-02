"""Check the types in the Python samples of the README with mypy."""

from __future__ import annotations

import re
import sys
import tempfile
import subprocess
from pathlib import Path

SAMPLE_RE = re.compile(r"^```py(?:thon)?\n(.*?)^```$", re.DOTALL | re.MULTILINE)


def main() -> int:
    readme = Path("README.md").read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory() as directory:
        for match in SAMPLE_RE.finditer(readme):
            code = match[1]
            if "(...)" in code or "my_field" in code:
                continue  # not a complete sample
            if not re.search(r"^client = |as client:", code, re.MULTILINE):
                name = "AsyncDodoPayments" if "await " in code else "DodoPayments"
                code = f"from dodopayments import {name}\nclient = {name}()\n{code}"
            line = readme.count("\n", 0, match.start()) + 1
            Path(directory, f"readme_line_{line}.py").write_text(code, encoding="utf-8")
        return subprocess.call([sys.executable, "-m", "mypy", "--disable-error-code=top-level-await", directory])


if __name__ == "__main__":
    raise SystemExit(main())
