#!/usr/bin/env python3
"""Explicit user-prefix install; never overwrite an unrelated executable or skill."""
import argparse
from pathlib import Path
import shutil
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prefix', type=Path, required=True)
    skills=parser.add_mutually_exclusive_group()
    skills.add_argument('--skill-dir', type=Path, help='optional explicit destination for Cairn skill')
    skills.add_argument('--agent', choices=('claude','codex'), help='explicitly install skill into this agent user directory')
    args = parser.parse_args()
    if args.agent:
        args.skill_dir=Path.home()/('.agents' if args.agent=='codex' else '.claude')/'skills/cairn'
    source = Path(__file__).resolve().parents[1]
    target = args.prefix.expanduser() / 'bin' / 'cairn'
    copies = [(source / 'cairn', target)]
    if args.skill_dir:
        skill = source / 'skills' / 'cairn'
        copies += [(p, args.skill_dir.expanduser() / p.relative_to(skill))
                   for p in skill.rglob('*') if p.is_file()]
    # Preflight the entire install before creating directories or copying files.
    for original, dest in copies:
        if dest.is_symlink() or (dest.exists() and (not dest.is_file() or dest.read_bytes() != original.read_bytes())):
            parser.error('refusing to overwrite %s; preserve or move it explicitly first' % dest)
    for original, dest in copies:
        dest.parent.mkdir(parents=True, exist_ok=True)
        if not dest.exists():
            with dest.open('xb') as stream:
                stream.write(original.read_bytes())
            shutil.copymode(original, dest)
    print('Installed %s' % target)
    print('Add %s to PATH in your shell, then run cairn init in your project.' % target.parent)
    print('Uninstall: remove only the installed executable and optional skill you selected.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
