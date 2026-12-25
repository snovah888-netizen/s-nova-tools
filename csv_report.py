# CSV集計レポート自動生成（新規開拓の実物）
import csv, collections, sys
path=sys.argv[1] if len(sys.argv)>1 else 'sample.csv'
rows=list(csv.DictReader(open(path,encoding='utf-8')))
print(f'行数: {len(rows)}')
for col in rows[0].keys() if rows else []:
    vals=[r[col] for r in rows]
    print(col, collections.Counter(vals).most_common(3))
