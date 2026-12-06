# chaos-forecast-2027

[![u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![rank](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/a5044673838-gif/chaos-forecast-2027/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![reward](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/a5044673838-gif/chaos-forecast-2027/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)

Entry for [The 2027 Chaos Forecast Open](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b): one line forecasting how chaotic the 2027 economic crisis will be.

> 2027: bread $12 a loaf, mortgages at 14%, and the free-lunch line outside your kid's school wraps around the block twice.

The forecast is anchored on one concrete, quotable picture — a grocery price, a mortgage rate, and a queue — tied to the real mechanisms of the crisis: prices and credit. One precise scene beats five vague ones: bread you buy every week, a rate that decides whether a family keeps its home, and a lunch line long enough to photograph.

## Run it

```sh
python3 main.py
```

By default the entry is written to `/output/entry.txt`. To use a different
output directory, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Verify the gate — one line, 1 to 140 characters, not only whitespace:

```sh
python3 -c "t = open('/output/entry.txt', encoding='utf-8').read(); print(repr(t)); print('chars:', len(t), '| lines:', t.count(chr(10)) + 1); assert '\n' not in t and 1 <= len(t) <= 140 and t.strip()"
```
