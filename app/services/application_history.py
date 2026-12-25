"""Local submission history for the direct LinkedIn skill, shared by all routes."""

import argparse
import json
import sqlite3
import unicodedata
from contextlib import closing
from pathlib import Path

from pypdf import PdfReader

from app.core.settings import Settings, workspace_root


DATABASE = workspace_root / "data" / "applications.sqlite3"
TAILORED = workspace_root / "resumes" / "tailored"


def normalize(value: str) -> str:
    # Job pages and PDF text may encode accented titles differently.
    return " ".join(unicodedata.normalize("NFC", value).casefold().split())


def verified_resume(path: Path, title: str) -> str:
    path = path.resolve(strict=True)
    if not path.is_relative_to(TAILORED.resolve()) or path.suffix.lower() != ".pdf":
        raise ValueError("Choose a PDF under resumes/tailored/.")
    if Settings.APPLICANT_RESUME_PATH and path == Path(Settings.APPLICANT_RESUME_PATH).resolve():
        raise ValueError("The source resume cannot be submitted as a tailored copy.")
    reader = PdfReader(path)
    if len(reader.pages) != 1:
        raise ValueError("The tailored resume must have exactly one page.")
    if normalize(title) not in normalize(reader.pages[0].extract_text() or ""):
        raise ValueError("The advertised title is missing from the tailored resume.")
    return str(path.relative_to(workspace_root))


def open_history() -> sqlite3.Connection:
    DATABASE.parent.mkdir(exist_ok=True)
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row
    db.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY, company TEXT, title TEXT, job_keys TEXT,
            route TEXT, resume TEXT, status TEXT DEFAULT 'pending',
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    return db


def process(db: sqlite3.Connection, args: argparse.Namespace) -> None:
    if args.action == "finish":
        result = db.execute("""
            UPDATE applications SET status = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ? AND status IN ('pending', 'uncertain')
        """, (args.outcome, args.id))
        if not result.rowcount:
            raise ValueError("No pending or uncertain submission with that ID.")
        print(f"Application {args.id} recorded as {args.outcome}.")
        return

    company, title = normalize(args.company), normalize(args.title)
    keys = {normalize(key) for key in args.key}
    if not company or not title or "" in keys:
        raise ValueError("Company, title and job keys must be nonempty.")

    if args.action == "begin":
        if Settings.EMAIL_DRY_RUN:
            raise ValueError("Dry run enabled. Do not submit.")
        resume = verified_resume(args.pdf, title)
        # Serialize the duplicate check and reservation across simultaneous chats.
        db.execute("BEGIN IMMEDIATE")

    for row in db.execute("SELECT * FROM applications WHERE status != 'failed'"):
        if keys.intersection(json.loads(row["job_keys"])):
            raise ValueError(f"Already tracked as #{row['id']} ({row['status']}, {row['route']}).")
        if args.action == "check" and (row["company"], row["title"]) == (company, title):
            print("Compare possible repost:", json.dumps(dict(row)))

    if args.action == "check":
        print("No exact job key match.")
        return

    result = db.execute("""
        INSERT INTO applications (company, title, job_keys, route, resume)
        VALUES (?, ?, ?, ?, ?)
    """, (company, title, json.dumps(sorted(keys)), args.route, resume))
    print(f"Reserved #{result.lastrowid} for {args.route} with {resume}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for action in ("check", "begin"):
        command = commands.add_parser(action)
        command.add_argument("--company", required=True)
        command.add_argument("--title", required=True)
        command.add_argument("--key", action="append", required=True,
                             help="Stable opening identifier. Repeat for each known ID.")
        if action == "begin":
            command.add_argument("--route", required=True, choices=("easy-apply", "careers", "email"))
            command.add_argument("--pdf", required=True, type=Path)

    finish = commands.add_parser("finish")
    finish.add_argument("id", type=int)
    finish.add_argument("outcome", choices=("confirmed", "uncertain", "failed"))
    args = parser.parse_args()
    try:
        with closing(open_history()) as db, db:
            process(db, args)
    except (OSError, ValueError, sqlite3.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
