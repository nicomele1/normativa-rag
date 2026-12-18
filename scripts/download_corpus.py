"""Download official corpus candidates, continuing after individual failures."""

from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).parents[1]
SOURCES = ROOT / "data" / "SOURCES.md"
RAW = ROOT / "data" / "raw"
URLS = [
    ("decreto-2555", "https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=40032", "Decreto 2555 de 2010"),
    ("circular-basica-juridica", "https://www.superfinanciera.gov.co/publicaciones/10083525/circular-basica-juridica/", "Circular Básica Jurídica"),
    ("superfinanciera", "https://www.superfinanciera.gov.co/", "Superintendencia Financiera de Colombia"),
]


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    lines = ["# Sources", "", "| ID | URL | Title | Status |", "|---|---|---|---|"]
    for identifier, url, title in URLS:
        target = RAW / f"{identifier}.html"
        status = "downloaded"
        try:
            target.write_bytes(urlopen(url, timeout=15).read())
        except Exception as exc:  # noqa: BLE001 - corpus downloads must continue
            status = f"manual fallback required: {type(exc).__name__}"
        lines.append(f"| {identifier} | {url} | {title} | {status} |")
    SOURCES.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
