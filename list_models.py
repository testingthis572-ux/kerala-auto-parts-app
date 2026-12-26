import json, re
t = open('/dev/stdin').read()
m = re.search(r'const PARTS=(\[.*\]);', t, re.S)
parts = json.loads(m.group(1))
# KEY order: sku,brand,model,gen,y0,y1,trim,fuel,cat,name,side,spec,stock,price,rack
models = set()
for p in parts:
    models.add(p[2])  # model index 2
for m in sorted(models):
    print(m)
