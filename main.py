import json, os
from math import erfc, log
for f in os.listdir('/input'):
    _, y = json.load(open('/input/' + f)).values()
    y = [(6 * sum((2 * i - n + 1) * a[i] for i in range(n)) / max(1, n**3 - n), n, a[0], sum(a) / n, v, log((p + 1) * (t + 1) / v), g)
    for g, *_, v, p, t, _, d in (x.values() for x in y)
    if (n := len(a := [log(x) for x in d if x])) and all(a[i] - a[i - 1] < 1.6 for i in range(n))]
    data = sorted(b for b, n, *_ in y if n > 13) or [0.1] * 10
    d, t = data[len(data) // 2], sum(data[-10:]) / 10
    best = sorted((-erfc(-(2 * (y - log(1e5 - v)) + (n + 22) * ((b := (1 - p) * (i - d)) + d) - 9 * erfc((x + 1) / 1.5) * b + p * (3 - y / 3 + x + 30 * d - 4 * max(0, a - 7)) + 7) / (1 + 4 * max(0, b) + p)), g)
    for i, n, a, y, v, x, g in y if v < 25000 and (p := 1 / (1 + (n**3 - n) * (t - d)**2 / 1.5)))
    m = max(0, int(200 * t - sum(x for x, g in best[:10]) - 2) // 15)
    json.dump([g for x, g in best[:10 if m > 2 else max(2 * m, sum(x < best[0][0] / 2.15**m for x, g in best[:3 * m]))]], open('/output/' + f[:-2] + 'out', 'w'))
