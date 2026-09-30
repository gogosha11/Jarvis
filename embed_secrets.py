"""Create the encrypted local secrets file used by the private build only."""
import base64
import sys
from pathlib import Path

KEY = b"jarvis-local-build-2026"

def main():
    source = Path(sys.argv[1] if len(sys.argv) > 1 else ".env")
    output = Path(sys.argv[2] if len(sys.argv) > 2 else "jarvis_secrets.dat")
    if not source.exists():
        raise SystemExit(f".env не найден: {source}")
    lines = []
    for line in source.read_text(encoding="utf-8-sig").splitlines():
        stripped = line.strip()
        if stripped and not stripped.startswith("#") and "=" in stripped:
            lines.append(stripped)
    if not lines:
        raise SystemExit(".env пустой или не содержит переменных.")
    payload = "\n".join(lines).encode("utf-8")
    encrypted = bytes(value ^ KEY[index % len(KEY)] for index, value in enumerate(payload))
    output.write_bytes(base64.b64encode(encrypted))
    print(f"Секреты подготовлены для локальной сборки: {output}")

if __name__ == "__main__":
    main()