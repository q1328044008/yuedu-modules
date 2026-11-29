#!/usr/bin/env python3
"""每天跑一次：检查 yuedu-modules 里所有榜单是否还能从源站抓到数据。

规则本身是静态的，但源站改版会让选择器失效——这个脚本就是替你盯着。
只用标准库，GitHub Actions 的 ubuntu runner 直接能跑。
"""

import json
import re
import sys
import time
import urllib.error
import urllib.request

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
)

# 两个源站的页面结构特征
SITES = {
    "daosearch.io": {
        "name": "DaoSearch",
        "item": r'<li class="row-with-save"',
        "fields": {
            "书名": r'class="chart-book">\s*<strong>',
            "作者": r'class="chart-byline"',
            "封面": r'class="chart-cover">.*?<img ',
            "简介": r'class="row-desc"',
            "分类": r'meta-genre',
        },
        "min_rows": 5,
        "strict": True,      # 失败就算错
        "retries": 3,
    },
    "leida.lzys.cc": {
        "name": "书荒雷达",
        "item": r'<article class="book-row',
        "fields": {
            "书名": r'class="row-title"',
            "作者": r'class="book-meta">\s*<a ',
            "封面": r'class="book-cover"',
            "简介": r'class="row-summary"',
        },
        "min_rows": 2,
        "strict": False,     # 站点本身不稳，超时只算警告
        "retries": 3,
    },
}


def fetch(url, retries):
    """抓页面；失败重试。返回 (html, err)。"""
    last = ""
    for i in range(retries):
        try:
            req = urllib.request.Request(
                url,
                headers={
                    "User-Agent": UA,
                    "Accept-Language": "zh-CN,zh;q=0.9",
                    "Accept": "text/html,application/xhtml+xml",
                },
            )
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.read().decode("utf-8", "replace"), None
        except Exception as exc:                      # noqa: BLE001
            last = f"{type(exc).__name__}: {exc}"
            if i + 1 < retries:
                time.sleep(5)
    return "", last


def site_of(url):
    for host in SITES:
        if host in url:
            return host, SITES[host]
    return None, None


def main():
    index = json.load(open("repo.json", encoding="utf-8"))
    problems, warnings, checked = [], [], 0

    print(f"仓库：{index.get('name')}")
    print(f"{'榜单':<14}{'条目':>5}  {'书名':>4}{'作者':>4}{'封面':>4}{'简介':>4}{'分类':>4}  状态")
    print("-" * 78)

    for entry in index["modules"]:
        with open(entry["url"], encoding="utf-8") as fh:
            module = json.load(fh)

        if module["id"] != entry["id"]:
            problems.append(f"{entry['url']}：文件里的 id（{module['id']}）和索引（{entry['id']}）不一致")
        if module["version"] != entry["version"]:
            problems.append(f"{entry['url']}：文件版本 {module['version']} ≠ 索引版本 {entry['version']}")

        for lst in module.get("modules", []):
            url = lst["request"]["url"]
            url = url.replace("{{page}}", "1")
            for param in lst.get("params", []):
                value = param.get("value", "")
                if param["name"] == "channel" and not value:
                    opts = param.get("enumOptions") or [{"value": ""}]
                    value = opts[0]["value"]
                url = url.replace("{{" + param["name"] + "}}", str(value))

            host, site = site_of(url)
            if site is None:
                problems.append(f"{module['id']}/{lst['id']}：请求地址不在已知站点 {url}")
                continue

            html, err = fetch(url, site["retries"])
            checked += 1
            label = f"{module['id']}/{lst['id']}"[:14]

            if err:
                msg = f"{label}（{site['name']}）抓取失败：{err}"
                (problems if site["strict"] else warnings).append(msg)
                print(f"{label:<14}{'-':>5}  {'':>4}{'':>4}{'':>4}{'':>4}{'':>4}  ✗ 抓取失败")
                continue

            rows = len(re.findall(site["item"], html))
            counts = {k: len(re.findall(p, html)) for k, p in site["fields"].items()}
            cells = "".join(f"{counts.get(k, 0):>4}" for k in ("书名", "作者", "封面", "简介", "分类"))
            missing = [k for k, n in counts.items() if rows > 0 and n < rows * 0.8]

            ok = rows >= site["min_rows"] and not missing
            state = "✓" if ok else "✗"
            print(f"{label:<14}{rows:>5}  {cells}  {state}" + ("  缺：" + "/".join(missing) if missing else ""))

            if not ok:
                msg = f"{label}（{site['name']}）只有 {rows} 条" + (f"，缺少字段：{'/'.join(missing)}" if missing else "")
                (problems if site["strict"] else warnings).append(msg)

    print("-" * 78)
    print(f"检查 {checked} 个榜单；错误 {len(problems)}，警告 {len(warnings)}")
    for w in warnings:
        print(f"  [警告] {w}")
    for p in problems:
        print(f"  [错误] {p}")

    if problems or warnings:
        summary = problems + warnings
        with open("check-report.txt", "w", encoding="utf-8") as fh:
            fh.write("\n".join(summary) + "\n")

    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
