"""Dependencies Dependabot's uv support cannot update, and the guard that keeps them ignored.

Dependabot looks a `pyproject.toml` requirement up in `uv.lock` by its raw name,
so `uvicorn[standard]` never matches the lock's `uvicorn`, and `[build-system]`
requirements are never locked at all. Either one has no previous version, which
discards the whole grouped update (dependabot/dependabot-core#16431).

    list <project dir>...   their package names, for `uv lock --upgrade-package`
    check                   fail unless each one is ignored in dependabot.yml
"""

import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REQUIREMENT = re.compile(r"\s*([A-Za-z0-9][A-Za-z0-9._-]*)\s*(?:\[([^\]]*)\])?")


def normalize(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def parse(requirement: str) -> tuple[str, list[str]]:
    match = REQUIREMENT.match(requirement)
    if not match:
        raise ValueError(f"unparseable requirement: {requirement!r}")
    extras = [normalize(e) for e in (match.group(2) or "").split(",") if e.strip()]
    return normalize(match.group(1)), sorted(extras)


def unmanaged(project_dir: Path) -> dict[str, str]:
    """Package name -> the name Dependabot gives it, for each one it has no locked version of."""
    pyproject = tomllib.loads((project_dir / "pyproject.toml").read_text())
    lock = tomllib.loads((project_dir / "uv.lock").read_text())
    locked = {normalize(p["name"]) for p in lock.get("package", [])}

    project = pyproject.get("project", {})
    declared = list(project.get("dependencies", []))
    for group in project.get("optional-dependencies", {}).values():
        declared += group
    for group in pyproject.get("dependency-groups", {}).values():
        declared += [r for r in group if isinstance(r, str)]
    build = pyproject.get("build-system", {}).get("requires", [])

    found = {}
    for name, extras in map(parse, declared):
        if extras:
            found[name] = f"{name}[{','.join(extras)}]"
    for name, _ in map(parse, build):
        if name not in locked:
            found[name] = name
    return found


def is_ignored(pattern: str, name: str) -> bool:
    # Dependabot's matcher: `*` is the only wildcard, everything else is literal.
    parts = pattern.lower().replace("_", "-").split("*")
    return re.fullmatch(".*".join(map(re.escape, parts)), name) is not None


def check() -> int:
    import yaml

    config = yaml.safe_load((ROOT / ".github/dependabot.yml").read_text())
    missing = []
    for update in config["updates"]:
        if update["package-ecosystem"] != "uv":
            continue
        # An ignore limited to some versions still lets the others through.
        patterns = [
            i["dependency-name"]
            for i in update.get("ignore", [])
            if "versions" not in i
        ]
        for directory in update.get("directories", [update.get("directory")]):
            for name in unmanaged(ROOT / directory.strip("/")).values():
                if not any(is_ignored(p, name) for p in patterns):
                    missing.append(f"{name} ({directory})")
    for entry in missing:
        print(
            f".github/dependabot.yml: add `{entry}` to the uv ignore list (see {Path(__file__).name})"
        )
    return 1 if missing else 0


def main(argv: list[str]) -> int:
    if argv[:1] == ["list"] and len(argv) > 1:
        names = set().union(*(unmanaged(Path(d)) for d in argv[1:]))
        print("\n".join(sorted(names)))
        return 0
    if argv == ["check"]:
        return check()
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
