"""Command-line interface.

Commands are thin wrappers over the notebook/application facade. WP01
implements ``status`` and ``config`` for real; every future stage command is
registered but exits with code 3 (NOT_IMPLEMENTED) or 4 (BLOCKED) and never
claims success.
"""

from __future__ import annotations

import argparse
import json
from collections.abc import Sequence
from pathlib import Path

from ..bootstrap import build_session
from ..domain.errors import ApprovalRequiredError, ConfigError, CourseworkError, NotImplementedError_
from ..domain.policies import ExecutionMode

EXIT_OK = 0
EXIT_CONFIG_ERROR = 2
EXIT_NOT_IMPLEMENTED = 3
EXIT_BLOCKED = 4
EXIT_USAGE = 5

FUTURE_COMMANDS = {
    "eda": "WP03",
    "silver": "WP05",
    "gold": "WP06",
    "prepare": "WP08",
    "train": "WP09",
    "lock": "WP09",
    "evaluate": "WP10",
    "demo": "WP11",
    "report": "WP11",
}

BRONZE_COMMANDS = ("acquire", "extract", "inventory", "audit", "split", "verify-split")


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="coursework-cv",
        description="Traffic scene understanding coursework foundation (WP01).",
    )
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="coursework root directory (default: current directory)")
    parser.add_argument("--config-dir", type=Path, default=None, help="override configuration directory (relative to root)")
    parser.add_argument("--approval", default=None, help="approval ID for an approved session")
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON where supported")
    subparsers = parser.add_subparsers(dest="command", metavar="<command>")

    subparsers.add_parser("status", help="Show configuration and stage readiness.")
    subparsers.add_parser("config", help="Validate and print the effective configuration digest.")

    for name in BRONZE_COMMANDS:
        bronze = subparsers.add_parser(name, help="Bronze data stage (authorized by the current prompt).")
        bronze.add_argument("--dataset", required=name not in {"verify-split"}, choices=["cityscapes", "kitti"])
        bronze.add_argument("--extra-package", action="append", default=[], help="additional package id to acquire (e.g. raw drives)")
        bronze.add_argument("--execute", action="store_true", help="request execution (requires an approval ID)")

    for name, work_package in FUTURE_COMMANDS.items():
        future = subparsers.add_parser(name, help=f"Deferred to {work_package}.")
        future.add_argument("--execute", action="store_true", help="request execution (still gated by approval)")
        future.add_argument("--approval", dest="command_approval", default=None, help="approval ID for this stage")
        future.add_argument("args", nargs="*", help="stage-specific references")

    return parser


def _status_lines(session) -> list[str]:
    settings = session.settings
    lines = [
        f"root: {session.root}",
        f"config_dir: {settings.config_dir}",
        f"config_sha256: {settings.digest}",
        f"execution_mode: {session.execution_mode.value}",
    ]
    unresolved = settings.unresolved()
    lines.append("pending_owner_decisions: " + (", ".join(unresolved) if unresolved else "none"))
    for section in sorted(settings.values):
        lines.append(f"config.{section}: loaded")
    lines.append("stages: foundation only (data stages deferred to WP02-WP11)")
    return lines


def _run_bronze(session, args, *, execution_enabled: bool) -> int:
    """Dispatch a bronze-stage command through the application pipeline."""

    if not execution_enabled:
        print("BLOCKED: bronze stages require --execute and an approval ID (--approval)")
        return EXIT_BLOCKED
    try:
        if args.command == "acquire":
            result = session.acquire(args.dataset, tuple(args.extra_package), execute=True)
        elif args.command == "extract":
            result = session.extract(args.dataset, execute=True)
        elif args.command == "inventory":
            result = session.inventory(args.dataset, execute=True)
        elif args.command == "audit":
            result = session.audit(args.dataset, execute=True)
        elif args.command == "split":
            result = session.split(None, {"dataset_id": args.dataset}, execute=True)
        else:  # verify-split
            result = session.verify_splits()
        print(json.dumps({"status": result.status.value, "stage": result.stage.value, "run_id": result.run_id}, indent=2))
        if hasattr(result, "payload") and result.payload is not None:
            print(json.dumps(result.payload, indent=2, default=str))
        return EXIT_OK if result.status.value == "SUCCESS" else EXIT_BLOCKED
    except ApprovalRequiredError as exc:
        print(f"BLOCKED: {exc}")
        return EXIT_BLOCKED
    except ConfigError as exc:
        print(f"BLOCKED: {exc}")
        return EXIT_BLOCKED
    except CourseworkError as exc:
        print(f"FAILED: {exc.code.value}: {exc.message}")
        return EXIT_CONFIG_ERROR


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI and return a process exit code."""

    parser = _build_parser()
    args = parser.parse_args(argv)
    if not args.command:
        parser.print_help()
        return EXIT_OK

    try:
        session = build_session(
            args.root,
            config_dir=args.config_dir,
            execution_mode=ExecutionMode.APPROVED if args.approval else ExecutionMode.READ_ONLY,
            approval_id=args.approval,
        )
    except CourseworkError as exc:
        print(f"error: {exc}")
        return EXIT_CONFIG_ERROR

    if args.command == "status":
        if getattr(args, "json", False):
            print(json.dumps(session.summary(), indent=2, default=str))
        else:
            for line in _status_lines(session):
                print(line)
        return EXIT_OK

    if args.command == "config":
        summary = session.summary()
        print(json.dumps({"config_sha256": summary["config_sha256"], "pending": summary["pending_decisions"]}, indent=2))
        return EXIT_OK

    if args.command in BRONZE_COMMANDS:
        if args.command == "verify-split":
            return _run_bronze(session, args, execution_enabled=True)
        return _run_bronze(session, args, execution_enabled=bool(args.execute and args.approval))

    work_package = FUTURE_COMMANDS[args.command]
    try:
        raise NotImplementedError_(args.command, work_package)
    except NotImplementedError_ as exc:
        print(f"NOT_IMPLEMENTED: {exc.message}")
        return EXIT_NOT_IMPLEMENTED
    except ApprovalRequiredError as exc:
        print(f"BLOCKED: {exc}")
        return EXIT_BLOCKED
    except ConfigError as exc:
        print(f"BLOCKED: {exc}")
        return EXIT_BLOCKED


__all__ = ["EXIT_BLOCKED", "EXIT_CONFIG_ERROR", "EXIT_NOT_IMPLEMENTED", "EXIT_OK", "FUTURE_COMMANDS", "main"]
