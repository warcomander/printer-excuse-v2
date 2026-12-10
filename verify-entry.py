"""Fresh verifier for the Printer Excuse v2 entry.

Reproduces the grader conditions locally:
  1. /output/entry.txt is valid UTF-8 text, 1-160 characters, not only
     whitespace, exactly one line, no trailing newline.
  2. Two runs of main.py produce byte-identical output (deterministic).
  3. main.py uses the standard library only and contains no network,
     subprocess, or eval/exec calls.

Exit code 0 only when every check passes.
"""

import hashlib
import io
import re
import subprocess
import sys
import tokenize
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MAIN = ROOT / "main.py"
OUTPUT = Path("/output/entry.txt")

EXPECTED = (
    "At 8:57 I promised Mrs. Hart her 30-page grant by nine, and at 9:00 "
    "the printer printed her name on all 30 pages \u2014 and nothing else."
)

BANNED_TOKENS = (
    "socket",
    "urllib",
    "requests",
    "http.client",
    "subprocess",
    "os.system",
    "os.popen",
    "eval(",
    "exec(",
    "__import__",
    "open(",
)

failures = []


def check(name, ok, detail=""):
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name}" + (f" — {detail}" if detail else ""))
    if not ok:
        failures.append(name)


def run_main():
    result = subprocess.run(
        [sys.executable, str(MAIN)],
        capture_output=True,
        text=True,
        timeout=30,
    )
    if result.returncode != 0:
        check("main.py exits 0", False, result.stderr.strip()[-300:])
        return None
    return OUTPUT.read_bytes()


def main() -> int:
    check("main.py exists", MAIN.is_file())
    source = MAIN.read_text(encoding="utf-8")

    # Scan code only: strip string literals and comments so a docstring
    # merely mentioning a banned word cannot false-positive.
    code_only = "".join(
        tok.string
        for tok in tokenize.generate_tokens(io.StringIO(source).readline)
        if tok.type not in (tokenize.STRING, tokenize.COMMENT)
    )
    banned_found = [t for t in BANNED_TOKENS if t in code_only]
    check("no network/subprocess/eval tokens in main.py", not banned_found,
          f"found: {banned_found}" if banned_found else "clean")
    imports = sorted(set(re.findall(r"^(?:from|import)\s+([a-zA-Z_][a-zA-Z0-9_]*)",
                                    source, re.MULTILINE)))
    check("stdlib-only imports", all(m in sys.stdlib_module_names for m in imports),
          f"imports: {imports}")

    first = run_main()
    second = run_main()
    if first is None or second is None:
        check("main.py runs", False)
    else:
        check("deterministic: two runs byte-identical", first == second,
              f"sha256 {hashlib.sha256(first).hexdigest()[:16]}")
        data = first
        try:
            text = data.decode("utf-8")
            check("output is valid UTF-8", True)
        except UnicodeDecodeError as exc:
            check("output is valid UTF-8", False, str(exc))
            text = ""
        check("output is exactly the expected line", text == EXPECTED,
              f"{len(text)} chars" if text else "undecodable")
        check("length 1-160 characters", 1 <= len(text) <= 160,
              f"{len(text)} chars")
        check("single line (no newline/CR)", "\n" not in text and "\r" not in text)
        check("no trailing newline", not text.endswith("\n"))
        check("not only whitespace", bool(text.strip()))
        check("byte size matches expected", len(data) == len(EXPECTED.encode("utf-8")),
              f"{len(data)} bytes")

    print()
    if failures:
        print(f"FAILED: {len(failures)} check(s): {', '.join(failures)}")
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
