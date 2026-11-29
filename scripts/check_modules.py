#!/usr/bin/env python3
# Linguist refresh: see .gitattributes
"""每天跑一次：自检模块文件 + 实测源站还能不能抓到榜单。

两件事分开算：
  1) 结构自检（一定跑得通）——索引和文件对不上、必填字段缺、hosts 漏配，都算错误。
  2) 源站实测——DaoSearch 对 GitHub Actions 的数据中心 IP 会返回 403（Cloudflare），
     所以只记为「无法验证」，不算坏；书荒雷达能抓，超时算警告。
     真正判断“网站改版了”的依据是：HTTP 200 但抓不到榜单条目或字段。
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
    },
}

BLOCK_CODES = (401, 403, 429, 503)


def fetch(url, retries=2, timeout=30):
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
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.status, resp.read().decode("utf-8", "replace"), None
        except urllib.error.HTTPError as exc:
            return exc.code, "", f"HTTP {exc.code}"
        except Exception as exc:                       # noqa: BLE001
            last = f"{type(exc).__name__}"
            if i + 1 < retries:
                time.sleep(4)
    return None, "", last


def site_of(url):
    for host, site in SITES.items():
        if host in url:
            return host, site
    return None, None


def check_structure(index, modules):
    errs = []
    seen = {}
    for entry in index["modules"]:
        mod = modules.get(entry["url"])
        if mod is None:
            errs.append(f"{entry['url']}：文件不存在")
            continue
        if mod.get("id") != entry["id"]:
            errs.append(f"{entry['url']}：文件 id={mod.get('id')} ≠ 索引 id={entry['id']}")
        if mod.get("version") != entry["version"]:
            errs.append(f"{entry['url']}：文件版本 {mod.get('version')} ≠ 索引版本 {entry['version']}")
        if mod.get("id") in seen:
            errs.append(f"id 重复：{mod.get('id')}")
        seen[mod.get("id")] = True

        hosts = [h.lower() for h in mod.get("hosts", [])]
        if not hosts:
            errs.append(f"{mod.get('id')}：hosts 为空")
        if not (mod.get("modules") or mod.get("search") or mod.get("lookup")):
            errs.append(f"{mod.get('id')}：没有任何清单")
        if not mod.get("author"):
            errs.append(f"{mod.get('id')}：没有 author")

        for lst in mod.get("modules", []):
            where = f"{mod.get('id')}/{lst.get('id')}"
            if not lst.get("id") or not lst.get("title"):
                errs.append(f"{where}：list 缺 id/title")
            rules = lst.get("list") or {}
            for key in ("items", "title"):
                if not rules.get(key):
                    errs.append(f"{where}：list 缺 {key} 规则")
            url = (lst.get("request") or {}).get("url", "")
            host = re.sub(r"^https?://", "", url).split("/")[0].split("?")[0].lower()
            if host and not any(host == h or h.startswith("*.") and host.endswith(h[1:]) for h in hosts):
                errs.append(f"{where}：{host} 不在 hosts 里")
    return errs


def main():
    index = json.load(open("repo.json", encoding="utf-8"))
    modules = {}
    for entry in index["modules"]:
        with open(entry["url"], encoding="utf-8") as fh:
            modules[entry["url"]] = json.load(fh)

    print(f"仓库：{index.get('name')}")
    print("")

    errors = check_structure(index, modules)
    print(f"结构自检：{'通过' if not errors else str(len(errors)) + ' 个问题'}")
    for e in errors:
        print(f"  [结构] {e}")

    notices, warnings, live_errors = [], [], []
    blocked_hosts = set()
    checked = 0

    print("")
    print(f"{'榜单':<22}{'条目':>5}  {'书名':>4}{'作者':>4}{'封面':>4}{'简介':>4}{'分类':>4}  状态")
    print("-" * 82)

    for entry in index["modules"]:
        mod = modules[entry["url"]]
        for lst in mod.get("modules", []):
            url = lst["request"]["url"].replace("{{page}}", "1")
            for param in lst.get("params", []):
                value = param.get("value", "")
                if param["name"] == "channel" and not value:
                    opts = param.get("enumOptions") or [{"value": ""}]
                    value = opts[0]["value"]
                url = url.replace("{{" + param["name"] + "}}", str(value))

            host, site = site_of(url)
            label = f"{mod['id'].split('.')[-1]}/{lst['id']}"
            if site is None:
                live_errors.append(f"{label}：未知站点 {url}")
                continue

            if host in blocked_hosts:
                print(f"{label:<22}{'-':>5}  {'':>4}{'':>4}{'':>4}{'':>4}{'':>4}  ⊘ 站点拒绝 GitHub IP")
                continue

            code, html, err = fetch(url)
            checked += 1

            if code in BLOCK_CODES:
                blocked_hosts.add(host)
                notices.append(f"{site['name']} 返回 HTTP {code}：GitHub 服务器 IP 被挡，无法从这里验证（不是模块坏了）")
                print(f"{label:<22}{'-':>5}  {'':>4}{'':>4}{'':>4}{'':>4}{'':>4}  ⊘ HTTP {code} 被挡")
                continue
            if code is None:
                (warnings if host == "leida.lzys.cc" else live_errors).append(f"{label}：抓取失败（{err}）")
                print(f"{label:<22}{'-':>5}  {'':>4}{'':>4}{'':>4}{'':>4}{'':>4}  ✗ {err}")
                continue

            rows = len(re.findall(site["item"], html))
            counts = {k: len(re.findall(p, html)) for k, p in site["fields"].items()}
            cells = "".join(f"{counts.get(k, 0):>4}" for k in ("书名", "作者", "封面", "简介", "分类"))
            missing = [k for k, n in counts.items() if rows > 0 and n < rows * 0.8]
            ok = rows >= site["min_rows"] and not missing
            print(f"{label:<22}{rows:>5}  {cells}  {'✓' if ok else '✗'}")
            if not ok:
                msg = f"{label}（{site['name']}）只有 {rows} 条" + (f"，缺字段：{'/'.join(missing)}" if missing else "")
                (warnings if host == "leida.lzys.cc" else live_errors).append(msg)

    print("-" * 82)
    print(f"实测 {checked} 个榜单：错误 {len(errors) + len(live_errors)}，警告 {len(warnings)}，跳过 {len(notices)}")
    for w in warnings:
        print(f"  [警告] {w}")
    for e in live_errors:
        print(f"  [错误] {e}")
    for n in notices:
        print(f"  [跳过] {n}")

    problems = errors + live_errors
    if problems:
        with open("check-report.txt", "w", encoding="utf-8") as fh:
            for p in problems:
                fh.write(p + "\n")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
