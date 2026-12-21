"""Map KinDER's registered variants to independent benchmark packages."""

from pathlib import Path

import kinder

import benchmarks

ROOT = Path(benchmarks.__file__).parent


def catalog():
    kinder.register_all_environments()
    return {
        name: sorted(data["variants"])
        for name, data in sorted(kinder.get_env_classes().items())
    }


def unavailable(families):
    return sorted(
        folder.name for folder in ROOT.iterdir()
        if (folder / "random_agent.py").exists() and folder.name not in families
    )


def select(families, target):
    if target == "all":
        missing = unavailable(families)
        if missing:
            raise ValueError(
                f"Unavailable benchmarks: {', '.join(missing)}. "
                "Check backend dependencies with --list."
            )
        return [(name, variant) for name, ids in families.items() for variant in ids]
    if target in families:
        return [(target, variant) for variant in families[target]]
    for name, ids in families.items():
        if target in ids:
            return [(name, target)]
    raise ValueError(f"Unknown or unavailable environment {target!r}. See --list.")


def scaffold(family, name):
    """Create an editable policy without replacing any existing implementation."""
    if not name.isidentifier() or not family.isidentifier():
        raise ValueError("Agent and benchmark names must be Python identifiers")
    folder = ROOT / family
    folder.mkdir(exist_ok=True)
    init = folder / "__init__.py"
    if not init.exists():
        init.write_text(f'"""KinDER {family} benchmark."""\n', encoding="utf-8")
    path = folder / f"{name}_agent.py"
    if path.exists() or path.with_suffix("").exists():
        return None
    template = Path(__file__).with_name("agent_template.py").read_text(encoding="utf-8")
    with path.open("x", encoding="utf-8") as stream:
        stream.write(template)
    return path
