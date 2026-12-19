import re
from pathlib import Path

from ai_labor.paper.build import build


def test_build_from_empty_directory(tmp_path: Path) -> None:
    manuscript = (Path(__file__).resolve().parents[2] / "paper/ai_labor.tex").read_text(
        encoding="utf-8"
    )
    inputs = set(re.findall(r"\\tableinput (tables/\w+\.tex)", manuscript))
    charts = set(re.findall(r"\\includegraphics\[[^]]*\]\{(figures/\w+\.pdf)\}", manuscript))
    assert len(inputs) == 12 and len(charts) == 4
    build(tmp_path)
    files = {p.relative_to(tmp_path).as_posix() for p in tmp_path.rglob("*") if p.is_file()}
    assert files == inputs | charts
    for path in charts:
        pdf = (tmp_path / path).read_bytes()
        assert pdf.startswith(b"%PDF-") and pdf.rstrip().endswith(b"%%EOF")
    for path in inputs:
        assert (tmp_path / path).read_text(encoding="utf-8").rstrip().endswith(r"\\")
