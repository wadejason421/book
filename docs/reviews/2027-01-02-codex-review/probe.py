"""重現審查時的反例。Python 3 + PyYAML、Bash、Node。只改暫存副本。"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]
SKILL = Path("skills/startup")
CARDS = Path("books/ai-solo-company/.cangjie/capabilities/cards")
DOMAIN = Path("domains/startup/domain.yaml")
SCRIPTS = Path(".claude/skills/make-skill/scripts")


def probe(tmp):
    files = [DOMAIN, SCRIPTS / "extract-limits.py", SCRIPTS / "check-dialog.js"]
    for folder in [SKILL, SKILL / "references", CARDS]:
        files.extend(p.relative_to(ROOT) for p in (ROOT / folder).glob("*.md"))
    for name in ("questions", "citations", "transcript", "transcript-check", "limits"):
        files.append(Path("test") / (name + ".py"))
    for f in files:
        (tmp / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / f, tmp / f)

    def change(path, old, new):
        text = (tmp / path).read_text()
        if text.count(old) != 1:
            raise ValueError(f"版本與審查時不同，請重新確認 {path}")
        (tmp / path).write_text(text.replace(old, new))

    def run(*args):
        p = subprocess.run(args, cwd=tmp, capture_output=True, text=True)
        print("$", *args, "→", p.returncode)
        print(p.stdout.strip(), p.stderr.strip())
        return p.returncode

    cards = {p.stem: p.read_text() for p in (tmp / CARDS).glob("*.md")}
    refs = {p.stem: p.read_text() for p in (tmp / SKILL / "references").glob("*.md")}
    rows = yaml.safe_load((tmp / DOMAIN).read_text())["capabilities"]
    ids = {row["id"].split(".")[-1] for row in rows}
    limits = set(re.findall(r"^## `([a-z0-9-]+)`", refs["LIMITS"], re.M))
    print("卡、領域、限制表數量", len(cards), len(ids), len(limits))
    print("與卡名的差集", ids ^ cards.keys(), limits ^ cards.keys())
    print("含警告符號的卡", sum("⚠" in t for t in cards.values()))
    print("B 段含「我從素材歸納」的卡", sum(
        "我從素材歸納" in t.split("\n## B ")[1].split("\n## ")[0] for t in cards.values()))

    # 題目只用自製的一筆。把舊路徑改到暫存根目錄，檢查邏輯不變。
    change("test/questions.py", '"test/questions/bank.yaml"', '"fake.yaml"')
    (tmp / "fake.yaml").write_text("questions: [{id: fake, ask: fake, expect: 1}]\n")
    py = sys.executable
    run(py, "test/questions.py")
    for flag in ("+o", "-o"):
        run("bash", "--noprofile", "--norc", "-c",
            f"set {flag} pipefail; fail=0; (exit 7) | tail -12 || fail=1; exit $fail")

    (tmp / "expect.md").write_text("## 必用\n- `pain-cost-test`\n")
    (tmp / "ask.md").write_text("連結對方打得開嗎？\n")
    (tmp / "noise.md").write_text("`alpha` `bravo` `charlie`。這一步是我推的。這張卡自己寫著。\n")
    run(py, "test/transcript.py", "ask.md", "expect.md")
    for f in ("ask.md", "noise.md"):
        run(py, "test/transcript-check.py", f)
    run(py, "test/limits.py")
    run(py, "test/citations.py")
    dialog = ["node", str(SCRIPTS / "check-dialog.js"), str(SKILL)]
    run(*dialog)
    change(SKILL / "SKILL.md", "③（station-3.md）", "③（missing.md）")
    run(*dialog)
    change(SKILL / "SKILL.md", "③（missing.md）", "③（station-3.md）")
    change(SKILL / "SKILL.md", "（這一條出自 `pain-cost-test`，Ch9）", "（`pain-cost-test`，Ch9）")
    run(py, "test/citations.py")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        probe(Path(directory))
