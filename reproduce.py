"""Audit references against the supplied hand-coded evidence key, not the web."""
import csv, sys
from pathlib import Path

path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('samples.csv')
with path.open(encoding='utf-8-sig') as f:
    rows = list(csv.DictReader(f))
available = set('ABC')
fast, checked, change = [], [], []
assert len({r['id'] for r in rows}) == len(rows)
for r in rows:
    i, cite, pos, neg = (r[k] for k in ('id','cited','support','opposes'))
    if (pos and neg) or (set(pos+neg)-available) or not cite:
        raise ValueError('本例每句只允许一个证据方向，依据限 A/B/C。')
    exists = cite in available
    correct = exists and cite == pos
    if exists: fast.append(i)
    if correct: checked.append(i)
    if pos and not correct: change.append(i)
    print(i, '有据' if pos else '相反' if neg else '未明',
          '引对' if correct else '没撑住' if exists else '找不到')
print('卡号存在',fast,'引对',checked,'快速检查误放',[i for i in fast if i not in checked])
print('正文有据但要换引用',change)
