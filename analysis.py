"""Rebuild the portfolio charts and tables with Python 3.9+."""
import calendar
import csv
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"


def chart(filename, title, values, ticks, unit, reference=None):
    width, height = 800, 320
    left, right, top, bottom = 68, 775, 42, 257
    low = min(0, min(ticks))
    high = max(ticks)
    def y(value):
        return bottom - (value-low)/(high-low)*(bottom-top)
    def x(i):
        return left + i*(right-left)/(len(values)-1)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img"><title>{title}</title><rect width="100%" height="100%" fill="white"/><g font-family="Arial" font-size="13" fill="#233743">', f'<text x="12" y="22">{unit}</text>']
    for t in ticks:
        parts += [f'<path d="M{left} {y(t)}H{right}" stroke="#d4dddf"/>',f'<text x="58" y="{y(t)+4}" text-anchor="end">{t:g}</text>']
    for series, color in [(reference, "#b35c25"), (values,"#12665e")]:
        if series is None:
            continue
        coords = " ".join(f"{x(i):.1f},{y(v):.1f}" for i,v in enumerate(series))
        parts.append(f'<polyline fill="none" stroke="{color}" stroke-width="2.8" points="{coords}"/>')
    labels = [(i,calendar.month_abbr[i+1]) for i in range(12)] if len(values)==12 else [(i,str(2008+i//12)) for i in range(0,len(values),36)]
    for i,label in labels:
        parts.append(f'<text x="{x(i)}" y="280" text-anchor="middle">{label}</text>')
    parts.append('<text x="68" y="309">Source: Macao DSEC, monthly visitor arrivals.</text></g></svg>')
    (DOCS/filename).write_text("".join(parts),encoding="utf8")


def seasonal(values):
    # Center a 12-month moving average between adjacent months.
    differences = [[] for _ in range(12)]
    for i in range(6,len(values)-6):
        trend = (sum(values[i-5:i+6]) + (values[i-6]+values[i+6])/2)/12
        differences[i%12].append(values[i]-trend)
    offsets = list(map(mean,differences))
    return [v-mean(offsets) for v in offsets]


def main():
    with (ROOT/"data/arrivals.csv").open() as f:
        rows = list(csv.DictReader(f))
    dates = [r["month"] for r in rows]
    assert dates == [f"{2008+i//12}-{1+i%12:02}" for i in range(223)]
    counts = [int(r["arrivals"]) for r in rows]
    assert min(counts)>=0
    chart("arrivals.svg","Monthly visitor entries, January 2008 to July 2026",[v/1e6 for v in counts],range(6),"Monthly entries (millions)")
    baseline, full = seasonal(counts[:144]), seasonal(counts)
    chart("seasonal.svg","Estimated calendar-month effect",[v/1000 for v in baseline],range(-500,601,100),"Entries above or below trend (thousands)",[v/1000 for v in full])
    print("Seasonal range (baseline and full):",[(calendar.month_abbr[a.index(min(a))+1],round(min(a)),calendar.month_abbr[a.index(max(a))+1],round(max(a))) for a in [baseline,full]])
    by_date = dict(zip(dates,counts))
    for date in ["2020-04","2023-01","2026-07"]:
        base = by_date["2019"+date[4:]]
        print(date, by_date[date], base, round(100*by_date[date]/base,2))
    for phase in [counts[:144], counts[144:180],counts[180:]]:
        print("Phase months and mean:",len(phase),round(mean(phase)))

if __name__ == "__main__":
    main()
