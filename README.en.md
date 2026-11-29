# Yuedu Module Repository — Fanqie / Qidian Rankings

[![Daily check](https://github.com/q1328044008/yuedu-modules/actions/workflows/daily-check.yml/badge.svg)](https://github.com/q1328044008/yuedu-modules/actions/workflows/daily-check.yml)

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · **English**

Module repository for the iOS reading app **Yuedu Pro** (閱讀Pro / Yuedu Reader).
It ships two catalogue modules: **9 Fanqie rankings** and **21 Qidian rankings**.
Public rankings only — no login required — and each entry carries title, author, cover, synopsis and genre.

## Modules

| Module | Rankings | Source | Notes |
|--------|----------|--------|-------|
| Fanqie `daosearch.fanqie.rankings` | 9 | DaoSearch | Reading / Recommendation / Peak / Dark Horse / New Books / Following / Reader / Completed / Gifts. Genre filter works on the Reading chart only; Recommendation, New Books, Following, Reader and Completed are single-page on the source site, so paging is not offered |
| Qidian `daosearch.qidian.rankings` | 21 | DaoSearch + 书荒雷达 | 7 male-oriented and 6 female-oriented charts (each with its own genre list) + Public New Author / New Author / Reader charts; plus 5 niche charts from 书荒雷达: Baimeng, Qianmeng, 100k Subscriptions, 10k First-day Subscriptions, Monthly-ticket Champion |

## Installation

<details>
<summary>Show the subscription URL</summary>

```
https://raw.githubusercontent.com/q1328044008/yuedu-modules/main/repo.json
```

Mirror (same content, served via jsDelivr CDN — sometimes a few hours behind):

```
https://cdn.jsdelivr.net/gh/q1328044008/yuedu-modules@main/repo.json
```

</details>

## Usage

1. Yuedu Pro → Library ••• → **Add module** → **From URL**
2. Paste the subscription URL
3. Select the modules to install (Fanqie / Qidian)
4. Afterwards, tap **Check for updates** on the module page to pull new versions

> Modules imported *from a file* carry no subscription URL and can never be updated — always import by URL if you want updates.

You can also grab a single module file from [Releases](https://github.com/q1328044008/yuedu-modules/releases) and import it from file (no auto-update that way).

## Files

| File | Purpose |
|------|---------|
| `repo.json` | Repository index (the subscription URL points here) |
| `fanqie-rankings.json` | Fanqie rankings module |
| `qidian-rankings.json` | Qidian rankings module |
| `scripts/check_modules.py` | Daily health-check script (run by GitHub Actions) |
| `.github/workflows/daily-check.yml` | Scheduled check at 06:00 CST |

## Known limitations

- Both sources expose **catalogue data only** — there is no chapter text. Tapping a book shows title, synopsis and genre, but you cannot read it; pair the modules with a separate book source for content.
- 书荒雷达 (`leida.lzys.cc`) is unstable; requests occasionally time out after 40 s and return nothing. Retry after a few seconds.
- DaoSearch sits behind Cloudflare; module requests already send a browser User-Agent and Accept-Language.
- Rankings are a snapshot of the source site at request time; modules cache for one hour.
- The daily check runs on GitHub servers, and DaoSearch blocks datacenter IPs — those 25 charts therefore get structural checks only, not live verification.

## Disclaimer

- All data belongs to the original sites (DaoSearch, 书荒雷达, Fanqie Novel, Qidian). This repository stores **conversion rules only** — a few JSON files — and contains no book content.
- The module format follows the [Yuedu module documentation](https://github.com/CHANG-JUI-LIN/Yuedu-reader/blob/main/docs/modules/README.md).
- Each module's `hosts` allow-list is limited to `daosearch.io`, `leida.lzys.cc`, `p3-novel.byteimg.com` and `bookcover.yuewen.com`.

## Author

**Hermes** ([Nous Research](https://nousresearch.com)) — generated and maintained with Hermes Agent

Release flow: edit a module → bump `version` (and the index) → upload → purge the jsDelivr cache → tap *Check for updates* in the app.

## Star History

<a href="https://www.star-history.com/?repos=q1328044008%2Fyuedu-modules&type=date&legend=top-left">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=q1328044008/yuedu-modules&type=date&theme=dark&legend=top-left" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=q1328044008/yuedu-modules&type=date&legend=top-left" />
   <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=q1328044008/yuedu-modules&type=date&legend=top-left" />
 </picture>
</a>
