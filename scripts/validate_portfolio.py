"""Check archived evidence, local links, and accidental private-file inclusion.

This validates the portfolio package, not the team's routing algorithms.
"""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import collections
import csv
import hashlib
import json
import re
import statistics

ROOT = Path(__file__).resolve().parents[1]


def slug(text):
    text = re.sub(r'[^\w\- ]', '', text.lower()).replace(' ', '-')
    return text


def main():
    errors = []
    docs = list(ROOT.rglob('*.md'))
    links = 0
    for file in docs:
        text = file.read_text(encoding='utf-8')
        for target in re.findall(r'\]\(([^)]+)\)', text):
            parts = urlsplit(target)
            if parts.scheme or parts.netloc:
                continue
            links += 1
            path = (file.parent / unquote(parts.path)).resolve() if parts.path else file
            if not path.is_relative_to(ROOT) or not path.exists():
                errors.append(f'Broken local link: {file.relative_to(ROOT)} -> {target}')
            elif parts.fragment and path.suffix == '.md':
                headings = {slug(x) for x in re.findall(r'^#+ (.+)$', path.read_text(encoding='utf-8'), re.M)}
                if unquote(parts.fragment) not in headings:
                    errors.append(f'Broken heading link: {file.relative_to(ROOT)} -> {target}')
    manifest = json.loads((ROOT/'results/source-manifest.json').read_text())
    for name, item in manifest['files'].items():
        file = ROOT/name
        if hashlib.sha256(file.read_bytes()).hexdigest() != item['sha256']:
            errors.append(f'Archive hash mismatch: {name}')
    with (ROOT/'results/raw/normal-runs.csv').open(encoding='utf-8', newline='') as f:
        raw = list(csv.DictReader(f))
    groups = collections.defaultdict(list)
    for row in raw:
        groups[(row['track'],row['size_label'],row['algorithm'],row['od_id'])].append(float(row['search_ms']))
    summaries = collections.defaultdict(list)
    for (track,size,algorithm,od), values in groups.items():
        if len(values) != 5:
            errors.append(f'Expected five repetitions: {track}/{size}/{algorithm}/{od}')
        summaries[(track,size,algorithm)].append(statistics.median(values))
    checked = 0
    with (ROOT/'results/raw/normal-summary.csv').open(encoding='utf-8', newline='') as f:
        for row in csv.DictReader(f):
            actual = statistics.median(summaries[(row['track'],row['size_label'],row['algorithm'])])
            if abs(actual-float(row['median_ms'])) > 0.00011:
                errors.append(f'Median mismatch: {row["size_label"]}/{row["algorithm"]}')
            checked += 1
    traffic_groups = collections.defaultdict(list)
    with (ROOT/'results/raw/traffic-runs.csv').open(encoding='utf-8', newline='') as f:
        for row in csv.DictReader(f):
            traffic_groups[(row['od_id'],row['scenario'],row['algorithm'])].append(float(row['search_ms']))
    traffic_aggregates = collections.defaultdict(list)
    for (_,scenario,algorithm),values in traffic_groups.items():
        if len(values) != 5:
            errors.append('Traffic group does not have five repetitions')
        traffic_aggregates[(scenario,algorithm)].append(statistics.median(values))
    traffic_summary = json.loads((ROOT/'results/raw/traffic-index.json').read_text())['summary']
    for row in traffic_summary:
        actual = statistics.median(traffic_aggregates[(row['scenario'],row['algorithm'])])
        if abs(actual-row['searchMs']) > 0.00011:
            errors.append(f'Traffic median mismatch: {row["scenario"]}/{row["algorithm"]}')
    import math
    with (ROOT/'results/raw/scaling-5-to-30km.csv').open(encoding='utf-8-sig',newline='') as f:
        extension = list(csv.DictReader(f))
    if collections.Counter(r['condition'] for r in extension) != {'fixed':10,'growing':10,'logarithmic_workload':10}:
        errors.append('Extension summary condition counts differ from the archive')
    fit = json.loads((ROOT/'results/extension-fit.json').read_text())
    selected = [r for r in extension if r['condition']=='logarithmic_workload']
    actual_y = [float(r['pairedMs']) for r in selected]
    mean_y = statistics.mean(actual_y)
    predicted_y = [fit['a']*math.log(int(r['nodes']))+fit['b'] for r in selected]
    actual_r2 = 1-sum((a-b)**2 for a,b in zip(actual_y,predicted_y))/sum((a-mean_y)**2 for a in actual_y)
    if abs(actual_r2-fit['r_squared'])>1e-10:
        errors.append('Descriptive extension fit does not match its archived points')
    files = [p for p in ROOT.rglob('*') if p.is_file() and '.git' not in p.parts]
    for path in files:
        rel = path.relative_to(ROOT)
        if path.stat().st_size > 90_000_000 or path.suffix.lower() in {'.mp4','.mov','.zip','.docx','.pptx'}:
            errors.append(f'Unexpected public artifact: {rel}')
        if path.suffix.lower() in {'.md','.py','.json','.csv','.txt','.yml','.yaml'}:
            text = path.read_text(encoding='utf-8-sig')
            # Assemble signatures to avoid matching this validator's own source.
            signatures = [r'[A-Za-z]:[\\/]' + r'Users[\\/]', r'[A-Za-z]:[\\/]' + '26' + r'년',
                          'github' + '_pat_' + r'[A-Za-z0-9_]+', 'gh' + 'p_' + r'[A-Za-z0-9]{20,}',
                          '-----BEGIN ' + r'(?:RSA |OPENSSH )?PRIVATE KEY-----']
            if any(re.search(s,text) for s in signatures):
                errors.append(f'Private path or credential signature: {rel}')
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'PASS: {len(docs)} Markdown files, {links} local links, {len(manifest["files"])} archive hashes, '
          f'{checked} normal and {len(traffic_summary)} traffic summary medians, {len(extension)} extension summaries, {len(files)} package files checked.')
    print('Manual owner review and Git publication have not been performed by this check.')


if __name__ == '__main__':
    main()
