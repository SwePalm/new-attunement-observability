"""Command line: python -m observatory <command>."""

from __future__ import annotations

import argparse
import asyncio
from dataclasses import replace

from . import METHOD_VERSION, ledger as L
from .backend import Router, StepFailed
from .close import close, cycles, lane, latest_dives
from .config import load_config
from .run import CHAIN, all_runs, execute, folder_of, plan, unfinished_run


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="python -m observatory",
        description=f"Attunement Observatory, method v{METHOD_VERSION}")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("run", help="do (or continue) this week's run")
    p.add_argument("--cohort", help="run this cohort instead of the one whose turn it is")
    p.add_argument("--themes", help="comma-separated themes, for a custom run")
    p.add_argument("--date", help="run folder date, YYYY-MM-DD (default: today)")
    p.add_argument("--budget", type=float, help="spending cap for this run in dollars, "
                   "overriding per_run_usd (use it to continue a run that hit its cap)")
    p.add_argument("--dry-run", action="store_true", help="show the plan, spend nothing")

    p = sub.add_parser("close", help="close the cycle: calibration, delta report, frameworks, outlook")
    p.add_argument("--budget", type=float, help="spending cap for this close in dollars, "
                   "overriding per_close_usd (use it to continue a close that hit its cap)")
    p.add_argument("--partial", action="store_true",
                   help="write frameworks and outlook even if some themes have no scenario yet")

    p = sub.add_parser("lane", help="let another model explore the same questions, for comparison")
    p.add_argument("--model", required=True)
    p.add_argument("--themes", help="comma-separated themes (default: all with a deep dive)")

    sub.add_parser("status", help="where things stand")
    sub.add_parser("next", help="print the next run's date and whether it is new (for scripts)")
    p = sub.add_parser("doctor", help="check the setup")
    p.add_argument("--live", action="store_true", help="also make one tiny paid call (about a cent)")

    args = parser.parse_args(argv)
    cfg = load_config()
    router = Router(cfg.anthropic_key, cfg.openrouter_key)

    if args.command == "run":
        themes = [t.strip().lower() for t in args.themes.split(",")] if args.themes else None
        state = plan(cfg, cohort=args.cohort, themes=themes, run_date=args.date)
        if args.dry_run:
            return show_plan(cfg, state)
        if state["status"] == "complete":
            raise SystemExit(f"The run in output/{folder_of(state)} is already complete. "
                             "Leave out --date to start a new one.")
        need_key(cfg)
        if args.budget:
            cfg = replace(cfg, per_run_usd=args.budget)
        asyncio.run(execute(cfg, router, state))
    elif args.command == "close":
        need_key(cfg)
        if args.budget:
            cfg = replace(cfg, per_close_usd=args.budget)
        asyncio.run(close(cfg, router, partial=args.partial))
    elif args.command == "lane":
        if not args.model.startswith("openrouter/"):
            need_key(cfg)
        themes = [t.strip().lower() for t in args.themes.split(",")] if args.themes else None
        asyncio.run(lane(cfg, router, args.model, themes=themes))
    elif args.command == "status":
        status(cfg)
    elif args.command == "next":
        state = plan(cfg)
        kind = "continue" if unfinished_run(cfg) else "done" if state["status"] == "complete" else "new"
        print(f"{folder_of(state)} {kind}")
    elif args.command == "doctor":
        doctor(cfg, router, live=args.live)


def need_key(cfg) -> None:
    if not cfg.anthropic_key:
        raise SystemExit("No ANTHROPIC_API_KEY found. Paste your key into the .env file.")


def show_plan(cfg, state: dict) -> None:
    run_dir = cfg.output_dir / folder_of(state)
    print(f"Run {folder_of(state)}, cohort {state['cohort']} ({state['status']})")
    print(f"Budget: ${cfg.per_run_usd:.2f}, already spent ${state.get('spent_usd', 0):.2f}\n")
    calls = 0
    for theme in state["themes"]:
        live = len(L.load(cfg.ledger_dir / f"{theme}.md").live)
        missing = [f.split(".")[0] for f in CHAIN if not (run_dir / theme / f).exists()]
        calls += sum({"grading": 1, "question": 1, "exploration": 1 + 2 * cfg.exploration_loops,
                      "scenario": 1, "bets": 1}[m] for m in missing)
        print(f"  {theme:15} {live:3} live claims to grade   to do: {', '.join(missing) or 'nothing'}")
    print(f"\nAbout {calls} model calls. Nothing was spent.")


def status(cfg) -> None:
    runs = all_runs(cfg)
    print(f"Method v{METHOD_VERSION}. {len(runs)} run(s), {len(cycles(cfg))} cycle close(s).\n")
    for state in runs[-6:]:
        print(f"  {folder_of(state):12}  {state['cohort']:20} {state['status']:9} ${state['spent_usd']:.2f}"
              + (f"  blocked: {', '.join(state['blocked'])}" if state["blocked"] else ""))
    dives = latest_dives(cfg)
    print(f"\nThemes with a v3 scenario: {len(dives)} of {len(cfg.themes)}")
    waiting = [t for t in cfg.themes if t not in dives]
    if waiting:
        print("Still waiting: " + ", ".join(waiting))
    live = sum(len(L.load(cfg.ledger_dir / f"{t}.md").live) for t in cfg.themes)
    print(f"Live open claims in the ledger: {live}")
    next_state = plan(cfg)
    verb = "Continue" if unfinished_run(cfg) else "Next"
    print(f"\n{verb}: run {folder_of(next_state)}, cohort {next_state['cohort']}")


def doctor(cfg, router, *, live: bool) -> None:
    ok = True

    def check(label: str, passed: bool, hint: str = "") -> None:
        nonlocal ok
        ok = ok and passed
        print(f"  [{'ok' if passed else 'FIX'}] {label}" + (f": {hint}" if hint and not passed else ""))

    env_file = cfg.root / ".env"
    if not env_file.exists():
        env_file.write_text((cfg.root / ".env.example").read_text(encoding="utf-8"), encoding="utf-8")
        print("  Created .env for you. Open it and paste your key after ANTHROPIC_API_KEY=")
    check("ANTHROPIC_API_KEY in .env", bool(cfg.anthropic_key), "open .env and paste your key")
    try:
        import claude_agent_sdk
        check(f"Claude Agent SDK {claude_agent_sdk.__version__}", True)
    except ImportError:
        check("Claude Agent SDK", False, "run: pip install -r requirements.txt")
    check(f"{len(cfg.themes)} themes in {len(cfg.cohorts)} cohorts", len(cfg.themes) == 22,
          "expected 22 themes")
    try:
        claims = sum(len(L.load(cfg.ledger_dir / f"{t}.md").open) for t in cfg.themes)
        check(f"ledger reads cleanly ({claims} open claims)", True)
    except Exception as exc:
        check("ledger reads cleanly", False, str(exc))
    prompts = ["lens", "question", "explore-open", "explore-ask", "explore-answer", "scenario",
               "bets", "grade", "calibrate", "delta", "framework", "meta", "outlook"]
    gone = [p for p in prompts if not (cfg.prompts_dir / f"{p}.md").exists()]
    check("all prompts present", not gone, ", ".join(gone))
    if live and ok:
        try:
            reply = asyncio.run(router.ask(prompt="Reply with the single word: ready",
                                           model=cfg.models["research"], max_usd=0.25))
            check(f"live call answered '{reply.text[:20]}' via {reply.auth or 'unknown auth'} "
                  f"(${reply.cost_usd:.4f})", True)
        except (StepFailed, SystemExit) as exc:
            check("live call", False, str(exc))
    print("\nAll good." if ok else "\nFix the items above, then run doctor again.")


if __name__ == "__main__":
    main()
