"""Atualiza a secao gerada do CHANGELOG.md a partir do historico Git."""

from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[1]
CHANGELOG = ROOT / "CHANGELOG.md"
START = "<!-- BEGIN GENERATED HISTORY -->"
END = "<!-- END GENERATED HISTORY -->"


def git_history():
    result = subprocess.run(
        ["git", "log", "--date=short", "--format=%h|%ad|%s", "-20"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    entries = []
    for line in result.stdout.splitlines():
        commit, date, subject = line.split("|", 2)
        entries.append(f"- `{commit}` ({date}) {subject}")
    return "\n".join(entries) or "- Nenhum commit encontrado."


def update():
    content = CHANGELOG.read_text(encoding="utf-8") if CHANGELOG.exists() else "# Changelog\n"
    generated = f"{START}\n{git_history()}\n{END}"
    if START in content and END in content:
        before = content.split(START, 1)[0]
        after = content.split(END, 1)[1]
        content = before + generated + after
    else:
        content = content.rstrip() + f"\n\n## Historico do repositorio\n\n{generated}\n"
    CHANGELOG.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    update()
    print(f"Changelog atualizado: {CHANGELOG.relative_to(ROOT)}")
