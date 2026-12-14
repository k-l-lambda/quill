"""wealth-peak-data.json — 抓取 wealth-peak.svg 用到的原始数据快照

来源：
  1. Forbes Real-Time Billionaires（forbes.com/forbesapi/person/rtb），抓取当日的全部条目：
     姓名、净资产（百万美元），按净资产降序，下标 + 1 即名次。
  2. World Inequality Database 全量包 wid_all_data.zip 中的 WID_data_WO-MER.csv
     （按市场汇率汇总的"世界"）：
       thweal992j  成年人（20 岁以上，夫妻均分）净个人财富的分位门槛，单位美元；
       ahweal992j  各分位段的平均财富；
       npopul992i  成年人口。
     全量包约 820 MB，这里只用 HTTP Range 读出 zip 目录和这一个成员（约 3 MB）。
  3. USD/CNY：欧洲央行参考汇率（api.frankfurter.dev）。

用法：python3 figs/wealth-peak-data.py [http代理]，默认代理 http://localhost:1091。
"""
import io
import json
import re
import sys
import urllib.request
import zipfile
from datetime import date

PROXY = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:1091'
OUT = '/home/camus/work/quill/figs/wealth-peak-data.json'
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({'http': PROXY, 'https': PROXY}))


def get(url, headers=None, timeout=300):
    req = urllib.request.Request(url, headers={'User-Agent': UA, **(headers or {})})
    with OPENER.open(req, timeout=timeout) as r:
        return r.read()


def forbes():
    url = ('https://www.forbes.com/forbesapi/person/rtb/0/position/true.json'
           '?fields=rank,personName,finalWorth,countryOfCitizenship,source&limit=4000')
    people = json.loads(get(url))['personList']['personsLists']
    people = [p for p in people if p.get('finalWorth')]
    people.sort(key=lambda p: -p['finalWorth'])
    return [[p['personName'], round(p['finalWorth'], 1)] for p in people]


class RangeFile(io.RawIOBase):
    """只读、可 seek 的远程文件，每次 read 发一个 Range 请求。"""

    def __init__(self, url):
        self.url, self.pos = url, 0
        req = urllib.request.Request(url, method='HEAD', headers={'User-Agent': UA})
        with OPENER.open(req, timeout=60) as r:
            self.size = int(r.headers['Content-Length'])

    def seekable(self):
        return True

    def readable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else (self.pos + off if whence == 1 else self.size + off)
        return self.pos

    def readinto(self, buf):
        n = min(len(buf), self.size - self.pos)
        if n <= 0:
            return 0
        data = get(self.url, {'Range': f'bytes={self.pos}-{self.pos + n - 1}'}, timeout=600)
        buf[:len(data)] = data
        self.pos += len(data)
        return len(data)


def wid():
    z = zipfile.ZipFile(io.BufferedReader(RangeFile('https://wid.world/bulk_download/wid_all_data.zip'),
                                          buffer_size=1 << 20))
    text = z.read('WID_data_WO-MER.csv').decode('utf8')
    thr, avg, pop = {}, {}, {}
    for line in text.splitlines()[1:]:
        _, var, pct, year, value = line.split(';')[:5]
        if var == 'npopul992i' and pct == 'p0p100':
            pop[int(year)] = float(value)
        m = re.fullmatch(r'p([\d.]+)p([\d.]+)', pct)
        if not m:
            continue
        if var == 'thweal992j':
            # 门槛只取决于下端 pX；不同的 pXpY 给出同一个值。
            thr.setdefault(int(year), {})[m.group(1)] = float(value)
        elif var == 'ahweal992j':
            avg.setdefault(int(year), {})[pct] = float(value)
    year = max(thr)
    return {'year': year, 'adults': pop[year],
            'threshold_usd': dict(sorted(thr[year].items(), key=lambda kv: float(kv[0]))),
            'mean_usd': {k: avg[year][k] for k in ('p0p100', 'p0p50', 'p90p100', 'p99p100', 'p99.999p100')
                         if k in avg[year]}}


def usdcny():
    d = json.loads(get('https://api.frankfurter.dev/v1/latest?base=USD&symbols=CNY', timeout=60))
    return {'date': d['date'], 'rate': d['rates']['CNY']}


if __name__ == '__main__':
    data = {'fetched': date.today().isoformat(), 'forbes': forbes(), 'wid': wid(), 'usdcny': usdcny()}
    with open(OUT, 'w') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    print(OUT, len(data['forbes']), data['wid']['year'], data['usdcny'])
