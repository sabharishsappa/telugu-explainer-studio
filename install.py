"""Copy the skill into one agent's local skills directory with no network calls."""
import argparse
from pathlib import Path
import shutil
import os

NAME = 'telugu-explainer-studio'
SOURCE = Path(__file__).resolve().parent / 'skills' / NAME
TARGETS = {
    'codex': Path(os.environ.get('CODEX_HOME', Path.home()/'.codex')) / 'skills',
    'claude': Path.home()/'.claude'/'skills',
    'opencode': Path(os.environ.get('XDG_CONFIG_HOME', Path.home()/'.config'))/'opencode'/'skills',
}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--agent', choices=TARGETS, default='codex')
    parser.add_argument('--dest', type=Path, help='Override parent skills directory')
    args = parser.parse_args()
    dest = (args.dest or TARGETS[args.agent]).expanduser().resolve() / NAME
    if dest.exists() or dest.is_symlink():
        parser.error(f'Already exists at {dest}. Keep local changes safe. Move it aside to reinstall.')
    if SOURCE in dest.parents or not (SOURCE/'SKILL.md').is_file():
        parser.error('Choose a destination outside the source and use a complete checkout.')
    if any(p.is_symlink() for p in SOURCE.rglob('*')):
        parser.error('Unexpected symlink in skill. Inspect the source before copying.')
    shutil.copytree(SOURCE,dest,ignore=shutil.ignore_patterns('__pycache__','*.pyc','.DS_Store'))
    print('Installed at',dest)
    print('Run with Python 3:',dest/'scripts'/'studio.py','doctor')

if __name__ == '__main__':
    main()
