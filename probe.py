import json, socket, time
from datetime import datetime, timezone, timedelta
from pathlib import Path

NOW = datetime.now(timezone.utc)
CUTOFF = NOW - timedelta(days=90)
DATA = Path('data')
DATA.mkdir(exist_ok=True)
STATUS = Path('status.json')

def sample(host):
    start = time.monotonic()
    try:
        with socket.create_connection((host, 8443), timeout=8):
            pass
        return [1, round((time.monotonic() - start) * 1000)]
    except OSError:
        return [0, None]

def parse_stamp(value):
    try:
        return datetime.fromisoformat(value.replace('Z', '+00:00')).astimezone(timezone.utc)
    except (ValueError, AttributeError):
        return None

def from_old(record):
    t = parse_stamp(record.get('time'))
    if not t:
        return None
    a = record.get('links', {}).get('algar', {})
    v = record.get('links', {}).get('vivo', {})
    return [int(t.timestamp()), int(bool(a.get('up'))), a.get('ms'), int(bool(v.get('up'))), v.get('ms')]

def normalize(rows):
    unique = {}
    for row in rows:
        if not isinstance(row, list) or len(row) != 5:
            continue
        try:
            stamp = int(row[0])
            dt = datetime.fromtimestamp(stamp, timezone.utc)
        except (ValueError, OverflowError, TypeError):
            continue
        if CUTOFF <= dt <= NOW + timedelta(minutes=2):
            unique[stamp] = [stamp, int(bool(row[1])), row[2], int(bool(row[3])), row[4]]
    return [unique[k] for k in sorted(unique)]

# Migrate the history already present in the current status.json.
try:
    old = json.loads(STATUS.read_text(encoding='utf-8'))
except (OSError, json.JSONDecodeError):
    old = {}
legacy = [x for x in (from_old(r) for r in old.get('history', [])) if x]

new = [int(NOW.timestamp()), *sample('ieabararaquaravx.ddns.net'), *sample('ieabararaquaravx02.ddns.net')]
monthly = {}
for file in DATA.glob('????-??.json'):
    try:
        rows = json.loads(file.read_text(encoding='utf-8')).get('samples', [])
    except (OSError, json.JSONDecodeError, AttributeError):
        rows = []
    rows = normalize(rows)
    if rows:
        monthly[file.stem] = rows
    else:
        file.unlink(missing_ok=True)
for row in normalize(legacy + [new]):
    month = datetime.fromtimestamp(row[0], timezone.utc).strftime('%Y-%m')
    monthly.setdefault(month, []).append(row)
for month, rows in monthly.items():
    rows = normalize(rows)
    if rows:
        (DATA / (month + '.json')).write_text(json.dumps({'samples': rows}, separators=(',', ':')) + '\n', encoding='utf-8')
    else:
        (DATA / (month + '.json')).unlink(missing_ok=True)
# Keep the small status.json for compatibility with the current dashboard.
status = {'history': [{'time': NOW.isoformat(), 'links': {'algar': {'up': bool(new[1]), 'ms': new[2]}, 'vivo': {'up': bool(new[3]), 'ms': new[4]}}}]}
STATUS.write_text(json.dumps(status, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')
print('Monitoramento concluido:', status)
