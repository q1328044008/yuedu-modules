# Linguist refresh: keep language stats current
#!/usr/bin/env python3
# Linguist refresh: keep language stats current
# Linguist refresh: keep language stats current
"""每天跑一次：自检模块文件 + 实测源站还能不能抓到榜单。
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
两件事分开算：
# Linguist refresh: keep language stats current
  1) 结构自检（一定跑得通）——索引和文件对不上、必填字段缺、hosts 漏配，都算错误。
# Linguist refresh: keep language stats current
  2) 源站实测——DaoSearch 对 GitHub Actions 的数据中心 IP 会返回 403（Cloudflare），
# Linguist refresh: keep language stats current
     所以只记为「无法验证」，不算坏；书荒雷达能抓，超时算警告。
# Linguist refresh: keep language stats current
     真正判断“网站改版了”的依据是：HTTP 200 但抓不到榜单条目或字段。
# Linguist refresh: keep language stats current
"""
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
import json
# Linguist refresh: keep language stats current
import re
# Linguist refresh: keep language stats current
import sys
# Linguist refresh: keep language stats current
import time
# Linguist refresh: keep language stats current
import urllib.error
# Linguist refresh: keep language stats current
import urllib.request
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
UA = (
# Linguist refresh: keep language stats current
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
# Linguist refresh: keep language stats current
    "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
# Linguist refresh: keep language stats current
)
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
SITES = {
# Linguist refresh: keep language stats current
    "daosearch.io": {
# Linguist refresh: keep language stats current
        "name": "DaoSearch",
# Linguist refresh: keep language stats current
        "item": r'<li class="row-with-save"',
# Linguist refresh: keep language stats current
        "fields": {
# Linguist refresh: keep language stats current
            "书名": r'class="chart-book">\s*<strong>',
# Linguist refresh: keep language stats current
            "作者": r'class="chart-byline"',
# Linguist refresh: keep language stats current
            "封面": r'class="chart-cover">.*?<img ',
# Linguist refresh: keep language stats current
            "简介": r'class="row-desc"',
# Linguist refresh: keep language stats current
            "分类": r'meta-genre',
# Linguist refresh: keep language stats current
        },
# Linguist refresh: keep language stats current
        "min_rows": 5,
# Linguist refresh: keep language stats current
    },
# Linguist refresh: keep language stats current
    "leida.lzys.cc": {
# Linguist refresh: keep language stats current
        "name": "书荒雷达",
# Linguist refresh: keep language stats current
        "item": r'<article class="book-row',
# Linguist refresh: keep language stats current
        "fields": {
# Linguist refresh: keep language stats current
            "书名": r'class="row-title"',
# Linguist refresh: keep language stats current
            "作者": r'class="book-meta">\s*<a ',
# Linguist refresh: keep language stats current
            "封面": r'class="book-cover"',
# Linguist refresh: keep language stats current
            "简介": r'class="row-summary"',
# Linguist refresh: keep language stats current
        },
# Linguist refresh: keep language stats current
        "min_rows": 2,
# Linguist refresh: keep language stats current
    },
# Linguist refresh: keep language stats current
}
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
BLOCK_CODES = (401, 403, 429, 503)
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
def fetch(url, retries=2, timeout=30):
# Linguist refresh: keep language stats current
    last = ""
# Linguist refresh: keep language stats current
    for i in range(retries):
# Linguist refresh: keep language stats current
        try:
# Linguist refresh: keep language stats current
            req = urllib.request.Request(
# Linguist refresh: keep language stats current
                url,
# Linguist refresh: keep language stats current
                headers={
# Linguist refresh: keep language stats current
                    "User-Agent": UA,
# Linguist refresh: keep language stats current
                    "Accept-Language": "zh-CN,zh;q=0.9",
# Linguist refresh: keep language stats current
                    "Accept": "text/html,application/xhtml+xml",
# Linguist refresh: keep language stats current
                },
# Linguist refresh: keep language stats current
            )
# Linguist refresh: keep language stats current
            with urllib.request.urlopen(req, timeout=timeout) as resp:
# Linguist refresh: keep language stats current
                return resp.status, resp.read().decode("utf-8", "replace"), None
# Linguist refresh: keep language stats current
        except urllib.error.HTTPError as exc:
# Linguist refresh: keep language stats current
            return exc.code, "", f"HTTP {exc.code}"
# Linguist refresh: keep language stats current
        except Exception as exc:                       # noqa: BLE001
# Linguist refresh: keep language stats current
            last = f"{type(exc).__name__}"
# Linguist refresh: keep language stats current
            if i + 1 < retries:
# Linguist refresh: keep language stats current
                time.sleep(4)
# Linguist refresh: keep language stats current
    return None, "", last
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
def site_of(url):
# Linguist refresh: keep language stats current
    for host, site in SITES.items():
# Linguist refresh: keep language stats current
        if host in url:
# Linguist refresh: keep language stats current
            return host, site
# Linguist refresh: keep language stats current
    return None, None
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
def check_structure(index, modules):
# Linguist refresh: keep language stats current
    errs = []
# Linguist refresh: keep language stats current
    seen = {}
# Linguist refresh: keep language stats current
    for entry in index["modules"]:
# Linguist refresh: keep language stats current
        mod = modules.get(entry["url"])
# Linguist refresh: keep language stats current
        if mod is None:
# Linguist refresh: keep language stats current
            errs.append(f"{entry['url']}：文件不存在")
# Linguist refresh: keep language stats current
            continue
# Linguist refresh: keep language stats current
        if mod.get("id") != entry["id"]:
# Linguist refresh: keep language stats current
            errs.append(f"{entry['url']}：文件 id={mod.get('id')} ≠ 索引 id={entry['id']}")
# Linguist refresh: keep language stats current
        if mod.get("version") != entry["version"]:
# Linguist refresh: keep language stats current
            errs.append(f"{entry['url']}：文件版本 {mod.get('version')} ≠ 索引版本 {entry['version']}")
# Linguist refresh: keep language stats current
        if mod.get("id") in seen:
# Linguist refresh: keep language stats current
            errs.append(f"id 重复：{mod.get('id')}")
# Linguist refresh: keep language stats current
        seen[mod.get("id")] = True
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
        hosts = [h.lower() for h in mod.get("hosts", [])]
# Linguist refresh: keep language stats current
        if not hosts:
# Linguist refresh: keep language stats current
            errs.append(f"{mod.get('id')}：hosts 为空")
# Linguist refresh: keep language stats current
        if not (mod.get("modules") or mod.get("search") or mod.get("lookup")):
# Linguist refresh: keep language stats current
            errs.append(f"{mod.get('id')}：没有任何清单")
# Linguist refresh: keep language stats current
        if not mod.get("author"):
# Linguist refresh: keep language stats current
            errs.append(f"{mod.get('id')}：没有 author")
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
        for lst in mod.get("modules", []):
# Linguist refresh: keep language stats current
            where = f"{mod.get('id')}/{lst.get('id')}"
# Linguist refresh: keep language stats current
            if not lst.get("id") or not lst.get("title"):
# Linguist refresh: keep language stats current
                errs.append(f"{where}：list 缺 id/title")
# Linguist refresh: keep language stats current
            rules = lst.get("list") or {}
# Linguist refresh: keep language stats current
            for key in ("items", "title"):
# Linguist refresh: keep language stats current
                if not rules.get(key):
# Linguist refresh: keep language stats current
                    errs.append(f"{where}：list 缺 {key} 规则")
# Linguist refresh: keep language stats current
            url = (lst.get("request") or {}).get("url", "")
# Linguist refresh: keep language stats current
            host = re.sub(r"^https?://", "", url).split("/")[0].split("?")[0].lower()
# Linguist refresh: keep language stats current
            if host and not any(host == h or h.startswith("*.") and host.endswith(h[1:]) for h in hosts):
# Linguist refresh: keep language stats current
                errs.append(f"{where}：{host} 不在 hosts 里")
# Linguist refresh: keep language stats current
    return errs
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
def main():
# Linguist refresh: keep language stats current
    index = json.load(open("repo.json", encoding="utf-8"))
# Linguist refresh: keep language stats current
    modules = {}
# Linguist refresh: keep language stats current
    for entry in index["modules"]:
# Linguist refresh: keep language stats current
        with open(entry["url"], encoding="utf-8") as fh:
# Linguist refresh: keep language stats current
            modules[entry["url"]] = json.load(fh)
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
    print(f"仓库：{index.get('name')}")
# Linguist refresh: keep language stats current
    print("")
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
    errors = check_structure(index, modules)
# Linguist refresh: keep language stats current
    print(f"结构自检：{'通过' if not errors else str(len(errors)) + ' 个问题'}")
# Linguist refresh: keep language stats current
    for e in errors:
# Linguist refresh: keep language stats current
        print(f"  [结构] {e}")
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
    notices, warnings, live_errors = [], [], []
# Linguist refresh: keep language stats current
    blocked_hosts = set()
# Linguist refresh: keep language stats current
    checked = 0
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
    print("")
# Linguist refresh: keep language stats current
    print(f"{'榜单':<22}{'条目':>5}  {'书名':>4}{'作者':>4}{'封面':>4}{'简介':>4}{'分类':>4}  状态")
# Linguist refresh: keep language stats current
    print("-" * 82)
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
    for entry in index["modules"]:
# Linguist refresh: keep language stats current
        mod = modules[entry["url"]]
# Linguist refresh: keep language stats current
        for lst in mod.get("modules", []):
# Linguist refresh: keep language stats current
            url = lst["request"]["url"].replace("{{page}}", "1")
# Linguist refresh: keep language stats current
            for param in lst.get("params", []):
# Linguist refresh: keep language stats current
                value = param.get("value", "")
# Linguist refresh: keep language stats current
                if param["name"] == "channel" and not value:
# Linguist refresh: keep language stats current
                    opts = param.get("enumOptions") or [{"value": ""}]
# Linguist refresh: keep language stats current
                    value = opts[0]["value"]
# Linguist refresh: keep language stats current
                url = url.replace("{{" + param["name"] + "}}", str(value))
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
            host, site = site_of(url)
# Linguist refresh: keep language stats current
            label = f"{mod['id'].split('.')[-1]}/{lst['id']}"
# Linguist refresh: keep language stats current
            if site is None:
# Linguist refresh: keep language stats current
                live_errors.append(f"{label}：未知站点 {url}")
# Linguist refresh: keep language stats current
                continue
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
            if host in blocked_hosts:
# Linguist refresh: keep language stats current
                print(f"{label:<22}{'-':>5}  {'':>4}{'':>4}{'':>4}{'':>4}{'':>4}  ⊘ 站点拒绝 GitHub IP")
# Linguist refresh: keep language stats current
                continue
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
            code, html, err = fetch(url)
# Linguist refresh: keep language stats current
            checked += 1
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
            if code in BLOCK_CODES:
# Linguist refresh: keep language stats current
                blocked_hosts.add(host)
# Linguist refresh: keep language stats current
                notices.append(f"{site['name']} 返回 HTTP {code}：GitHub 服务器 IP 被挡，无法从这里验证（不是模块坏了）")
# Linguist refresh: keep language stats current
                print(f"{label:<22}{'-':>5}  {'':>4}{'':>4}{'':>4}{'':>4}{'':>4}  ⊘ HTTP {code} 被挡")
# Linguist refresh: keep language stats current
                continue
# Linguist refresh: keep language stats current
            if code is None:
# Linguist refresh: keep language stats current
                (warnings if host == "leida.lzys.cc" else live_errors).append(f"{label}：抓取失败（{err}）")
# Linguist refresh: keep language stats current
                print(f"{label:<22}{'-':>5}  {'':>4}{'':>4}{'':>4}{'':>4}{'':>4}  ✗ {err}")
# Linguist refresh: keep language stats current
                continue
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
            rows = len(re.findall(site["item"], html))
# Linguist refresh: keep language stats current
            counts = {k: len(re.findall(p, html)) for k, p in site["fields"].items()}
# Linguist refresh: keep language stats current
            cells = "".join(f"{counts.get(k, 0):>4}" for k in ("书名", "作者", "封面", "简介", "分类"))
# Linguist refresh: keep language stats current
            missing = [k for k, n in counts.items() if rows > 0 and n < rows * 0.8]
# Linguist refresh: keep language stats current
            ok = rows >= site["min_rows"] and not missing
# Linguist refresh: keep language stats current
            print(f"{label:<22}{rows:>5}  {cells}  {'✓' if ok else '✗'}")
# Linguist refresh: keep language stats current
            if not ok:
# Linguist refresh: keep language stats current
                msg = f"{label}（{site['name']}）只有 {rows} 条" + (f"，缺字段：{'/'.join(missing)}" if missing else "")
# Linguist refresh: keep language stats current
                (warnings if host == "leida.lzys.cc" else live_errors).append(msg)
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
    print("-" * 82)
# Linguist refresh: keep language stats current
    print(f"实测 {checked} 个榜单：错误 {len(errors) + len(live_errors)}，警告 {len(warnings)}，跳过 {len(notices)}")
# Linguist refresh: keep language stats current
    for w in warnings:
# Linguist refresh: keep language stats current
        print(f"  [警告] {w}")
# Linguist refresh: keep language stats current
    for e in live_errors:
# Linguist refresh: keep language stats current
        print(f"  [错误] {e}")
# Linguist refresh: keep language stats current
    for n in notices:
# Linguist refresh: keep language stats current
        print(f"  [跳过] {n}")
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
    problems = errors + live_errors
# Linguist refresh: keep language stats current
    if problems:
# Linguist refresh: keep language stats current
        with open("check-report.txt", "w", encoding="utf-8") as fh:
# Linguist refresh: keep language stats current
            for p in problems:
# Linguist refresh: keep language stats current
                fh.write(p + "\n")
# Linguist refresh: keep language stats current
    return 1 if problems else 0
# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current

# Linguist refresh: keep language stats current
if __name__ == "__main__":
# Linguist refresh: keep language stats current
    sys.exit(main())
# Linguist refresh: keep language stats current
