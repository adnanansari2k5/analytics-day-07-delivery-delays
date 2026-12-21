"""Run from this directory with Python 3.10+ and matplotlib."""
import csv
import random
import sqlite3
from pathlib import Path
import matplotlib.pyplot as plt

rng = random.Random(707)
db = sqlite3.connect(':memory:')
db.execute('CREATE TABLE orders(id INTEGER PRIMARY KEY, slot TEXT, minutes INTEGER)')
rows = []
for slot, volume, typical in [('Morning', 320, 25), ('Afternoon', 480, 26),
                              ('Evening', 220, 29), ('Night', 100, 28)]:
    for _ in range(volume):
        rows.append((len(rows)+1, slot, max(1, round(rng.gauss(typical, 6)))))
db.executemany('INSERT INTO orders VALUES (?, ?, ?)', rows)
query = Path('slots.sql').read_text()
cursor = db.execute(query)
results = cursor.fetchall()
for name, header, data in [('orders', ['id','slot','minutes'], rows),
                           ('results', [x[0] for x in cursor.description], results)]:
    with open(name+'.csv','w',newline='') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(data)
for slot, n, late, pct in results:
    group = [m for _, s, m in rows if s == slot]
    assert n == len(group) and late == sum(m > 30 for m in group)
    assert abs(pct - 100*late/n) < 0.051
assert len(results) == 4 and sum(r[1] for r in results) == len(rows)
print('PASS: counts and rates verified against',len(rows),'orders')
fig, axes = plt.subplots(1,2,figsize=(12,6.4))
fig.subplots_adjust(left=.14,right=.94,top=.68,bottom=.2,wspace=.22)
ink = '#162d43'
fig.text(.055,.89,'DAY 07     /     DELIVERY OPERATIONS                                     SQL   +   PYTHON',color='#087c76',weight='bold',size=12)
fig.text(.055,.775,'Which shift has the biggest delay problem?',size=25,weight='bold',color=ink)
for ax, col, title in zip(axes,[3,2],['Late rate','Late orders']):
    vals = [r[col] for r in results]
    ax.barh(range(4),vals,height=.52,color=['#087c76' if v==max(vals) else '#b8d6df' for v in vals])
    for i,v in enumerate(vals):
        ax.text(v+max(vals)*.035,i,str(v)+('%' if col==3 else ''),va='center',size=14,color=ink,weight='bold')
    ax.set_xlim(0,max(vals)*1.35)
    ax.set_yticks(range(4),[r[0] if col==3 else '' for r in results],fontsize=13)
    ax.invert_yaxis()
    ax.set_xticks([])
    ax.tick_params(length=0)
    ax.spines[:].set_visible(False)
    ax.set_title(title,loc='left',color=ink,weight='bold',size=15)
fig.text(.055,.075,'Synthetic data   /   1,120 completed orders   /   Late = more than 30 minutes',size=12,color=ink)
fig.savefig('delays.png',dpi=150)
