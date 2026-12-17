#!/usr/bin/env python3
"""브레인, 닥터, 퍼널, 애드파일럿, 페르소나 시각화를 오프라인 HTML 파일로 만듭니다."""
import argparse
import copy
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODE_NAMES = {
    'brain': '브레인', 'doctor': '닥터', 'funnel': '퍼널',
    'adpilot': '애드파일럿', 'personas': '페르소나',
}
MODES = tuple(MODE_NAMES)


def merge(left, right):
    out = copy.deepcopy(left)
    for key, value in right.items():
        out[key] = merge(out[key], value) if isinstance(value, dict) and isinstance(out.get(key), dict) else value
    return out


def validate(data):
    if data.get('theme', 'mono') not in ('mono', 'dark', 'midnight', 'ember', 'mono-light'):
        raise ValueError('theme은 mono, dark, midnight, ember, mono-light 중에서 선택하세요.')
    pillars = data.get('brain', {}).get('pillars', [])
    ids = [p.get('id', f'dept-{i}') for i, p in enumerate(pillars)]
    if len(set(ids)) != len(ids):
        raise ValueError('brain.pillars의 각 항목에 서로 다른 ID를 지정하세요.')
    for pillar in pillars:
        if not pillar.get('name') or not isinstance(pillar.get('agents', []), list):
            raise ValueError('brain.pillars의 각 항목에 name과 agents 배열을 지정하세요.')
        for agent in pillar.get('agents', []):
            if not (isinstance(agent, str) and agent or isinstance(agent, dict) and agent.get('name')):
                raise ValueError('각 에이전트에 비어 있지 않은 이름을 입력하세요.')
    doctor = data.get('doctor', {})
    for axis in doctor.get('axes', []):
        for field in ('score', 'roster', 'freshness', 'sop'):
            if not isinstance(axis.get(field), (int, float)) or not 0 <= axis[field] <= 100:
                raise ValueError(f'doctor.axes[].{field} 값은 0부터 100까지의 숫자여야 합니다.')
    if doctor.get('health') is not None and not 0 <= doctor['health'] <= 100:
        raise ValueError('doctor.health에는 null 또는 0부터 100까지의 숫자를 입력하세요.')


def main():
    p = argparse.ArgumentParser(description=__doc__, add_help=False)
    p.add_argument('-h', '--help', action='help', help='도움말을 표시하고 종료합니다.')
    p.add_argument('--mode', choices=MODES, default='brain', help='기본 시각화 모드 (기본값 brain)')
    p.add_argument('--sections', default='', help='함께 표시할 보조 모드 (쉼표로 구분)')
    p.add_argument('--showcase', action='store_true', help='다섯 가지 모드를 전환할 수 있는 갤러리 만들기')
    p.add_argument('--title', help='페이지 제목')
    p.add_argument('--theme', choices=('mono', 'dark', 'midnight', 'ember', 'mono-light'), help='화면 테마')
    p.add_argument('--data', type=Path, help='입력 JSON 파일. 생략하면 내장 샘플을 사용합니다.')
    p.add_argument('--sample', action='store_true', help='내장 샘플에 입력 내용을 덮어쓰고 샘플로 표시합니다.')
    p.add_argument('--output', required=True, type=Path, help='저장할 새 HTML 파일 경로')
    args = p.parse_args()
    if args.output.exists():
        p.error(f'파일이 이미 있습니다. 다른 출력 경로를 지정하세요. ({args.output})')
    sections = list(dict.fromkeys(x.strip() for x in args.sections.split(',') if x.strip()))
    if any(x not in MODES for x in sections):
        p.error('--sections에는 다음 모드만 지정할 수 있습니다. ' + ', '.join(MODES))
    defaults = json.loads((ROOT / 'assets/examples/sample-data.json').read_text())
    if args.data:
        supplied = json.loads(args.data.read_text())
        if not isinstance(supplied, dict):
            p.error('--data 파일의 최상위 값은 JSON 객체여야 합니다.')
        base = defaults if args.sample else {'title': MODE_NAMES[args.mode], 'theme': 'mono', 'sample': False, 'brain': {'pillars': []}}
        data = merge(base, supplied)
        if args.sample:
            data['sample'] = True
    else:
        data = defaults
        if args.mode != 'brain':
            # 다른 모드에서는 브레인 전용 설명 대신 각 모드의 안내를 사용한다.
            data.pop('eyebrow', None)
            data.pop('subtitle', None)
    data.update(mode=args.mode, sections=sections, showcase=args.showcase)
    if args.title:
        data['title'] = args.title
    elif not args.data:
        data['title'] = '브레인 HTML · 시각화 갤러리' if args.showcase else MODE_NAMES[args.mode]
    if args.theme:
        data['theme'] = args.theme
    try:
        validate(data)
    except (ValueError, TypeError, KeyError) as error:
        p.error(str(error))
    # Escaping < blocks </script> breakouts from user-authored content. React
    # escapes display text; style/script resources are trusted local build assets.
    config = json.dumps(data, ensure_ascii=False).replace('&', '\\u0026').replace('<', '\\u003c').replace('>', '\\u003e').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')
    js = (ROOT / 'assets/dist/runtime.js').read_text()
    js = re.sub(r'</script', r'<\\/script', js, flags=re.I)
    css = (ROOT / 'assets/dist/styles.css').read_text()
    notices = '\n\n'.join(p.read_text() for p in sorted((ROOT / 'assets/licenses').glob('*.txt')))
    document = f'''<!doctype html>
<html lang="ko" data-theme="{html.escape(data.get('theme', 'mono'), quote=True)}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="generator" content="brain-html — Command Center visualization extraction">
<title>{html.escape(data.get('title', 'BRAIN / HTML'))}</title>
<style>{css}</style></head><body>
<div id="root"></div><noscript>이 시각화에는 JavaScript가 필요합니다.</noscript>
<script type="application/json" id="brain-html-config">{config}</script>
<script>{js}</script>
<template id="brain-html-licenses">{html.escape(notices)}</template>
</body></html>'''
    args.output.parent.mkdir(parents=True, exist_ok=True)
    # Exclusive create also protects against a file appearing during generation.
    with args.output.open('x') as output:
        output.write(document)
    source = '샘플 데이터' if data.get('sample') else '입력 데이터'
    mode = '갤러리' if args.showcase else MODE_NAMES[args.mode]
    print(f'{mode} · {source} · {len(document.encode()):,}바이트 저장 완료 — {args.output.resolve()}')


if __name__ == '__main__':
    main()
