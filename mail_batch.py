import csv
rows=[{'name':'A社','amount':'120,000'},{'name':'B社','amount':'85,000'}]
for r in rows:
    print(f"{r['name']} 御中\n今月分のご請求額は{r['amount']}円です。ご確認をお願いいたします。\n---")
