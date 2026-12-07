"""Settings: observatory.toml for choices, .env for secrets."""

from __future__ import annotations

import os
import tomllib
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_env(path: Path) -> dict[str, str]:
    """Read KEY=value lines from a .env file.

    Written by hand instead of using a library so the project has one
    dependency only. Values already set in the real environment win, which
    is what lets a scheduled job pass the key in as a secret.
    """
    values: dict[str, str] = {}
    if path.exists():
        for raw in path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            values[key.strip()] = value.strip().strip("'\"")
    for key in ("ANTHROPIC_API_KEY", "OPENROUTER_API_KEY"):
        if os.environ.get(key):
            values[key] = os.environ[key]
    return values


@dataclass(frozen=True)
class Config:
    root: Path
    models: dict[str, str]
    per_run_usd: float
    per_call_usd: float
    per_close_usd: float
    parallel: int
    exploration_loops: int
    bets_per_theme: int
    answer_words: int
    effort: dict[str, str]
    framework_models: list[str]
    cohorts: dict[str, list[str]]
    anthropic_key: str
    openrouter_key: str

    @property
    def themes(self) -> list[str]:
        return [t for members in self.cohorts.values() for t in members]

    @property
    def ledger_dir(self) -> Path:
        return self.root / "ledger"

    @property
    def output_dir(self) -> Path:
        return self.root / "output"

    @property
    def prompts_dir(self) -> Path:
        return self.root / "prompts"

    def cohort_of(self, theme: str) -> str:
        for name, members in self.cohorts.items():
            if theme in members:
                return name
        raise KeyError(theme)


def load_config(root: Path = ROOT) -> Config:
    data = tomllib.loads((root / "observatory.toml").read_text(encoding="utf-8"))
    env = load_env(root / ".env")
    cfg = Config(
        root=root,
        models=dict(data["models"]),
        per_run_usd=float(data["budget"]["per_run_usd"]),
        per_call_usd=float(data["budget"]["per_call_usd"]),
        per_close_usd=float(data["budget"]["per_close_usd"]),
        parallel=int(data["run"]["parallel"]),
        exploration_loops=int(data["run"]["exploration_loops"]),
        bets_per_theme=int(data["run"]["bets_per_theme"]),
        answer_words=int(data["run"].get("answer_words", 700)),
        effort=dict(data.get("effort", {})),
        framework_models=list(data["framework"]["models"]),
        cohorts={k: list(v) for k, v in data["cohorts"].items()},
        anthropic_key=env.get("ANTHROPIC_API_KEY", ""),
        openrouter_key=env.get("OPENROUTER_API_KEY", ""),
    )
    problems = check_config(cfg)
    if problems:
        raise SystemExit("observatory.toml: " + "; ".join(problems))
    return cfg


def check_config(cfg: Config) -> list[str]:
    """Catch the mistakes that would silently corrupt a run."""
    problems = []
    themes = cfg.themes
    if len(themes) != len(set(themes)):
        problems.append("a theme appears in more than one cohort")
    missing = [t for t in themes if not (cfg.ledger_dir / f"{t}.md").exists()]
    if missing:
        problems.append(f"no ledger file for: {', '.join(missing)}")
    orphans = sorted(
        p.stem for p in cfg.ledger_dir.glob("*.md")
        if p.stem not in themes and p.stem not in ("README", "CALIBRATION")
    )
    if orphans:
        problems.append(f"ledger themes missing from the cohorts: {', '.join(orphans)}")
    for role in ("imagine", "research", "reflect"):
        if role not in cfg.models:
            problems.append(f"[models] needs '{role}'")
    return problems
