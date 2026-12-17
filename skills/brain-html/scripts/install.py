#!/usr/bin/env python3
"""기존 폴더를 덮어쓰지 않고 Codex 전역 스킬 폴더에 설치합니다."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil

SOURCE = Path(__file__).resolve().parents[1]


def manifest(root):
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts
            and p.name != '.DS_Store' and p.suffix != '.pyc'}


def main():
    parser = argparse.ArgumentParser(description=__doc__, add_help=False)
    parser.add_argument('-h', '--help', action='help', help='도움말을 표시하고 종료합니다.')
    parser.add_argument('--destination', type=Path, help='설치할 새 폴더 경로', default=Path(os.environ.get('CODEX_HOME', str(Path.home() / '.codex'))) / 'skills' / 'brain-html')
    args = parser.parse_args()
    destination = args.destination.expanduser().absolute()
    if destination.exists() or destination.is_symlink():
        parser.error(f'이미 존재하는 폴더입니다. 파일을 변경하지 않았습니다. ({destination})')
    expected = manifest(SOURCE)
    shutil.copytree(SOURCE, destination, ignore=shutil.ignore_patterns('__pycache__', '*.pyc', '.DS_Store'))
    actual = manifest(destination)
    if expected != actual:
        raise RuntimeError('설치한 파일의 SHA-256 해시가 원본과 일치하지 않습니다.')
    print(f'설치 완료 — {destination} (파일 {len(actual)}개의 SHA-256 검증 완료)')


if __name__ == '__main__':
    main()
