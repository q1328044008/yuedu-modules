<p align="center">
  <strong>Yuedu Module Repository</strong><br>
  Fanqie / Qidian Rankings
</p>

<p align="center">
  <a href="README.md">简体中文</a> ·
  <a href="README.zh-Hant.md">繁體中文</a> ·
  <a href="README.en.md">English</a>
</p>

<p align="center">
  <a href="https://github.com/q1328044008/yuedu-modules/actions/workflows/daily-check.yml">
    <img src="https://github.com/q1328044008/yuedu-modules/actions/workflows/daily-check.yml/badge.svg" alt="Daily check">
  </a>
  <img src="https://img.shields.io/badge/module%20format-3.0.2-blue" alt="Module format 3.0.2">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT license">
</p>

> Built on the module format of [Yuedu-reader](https://github.com/CHANG-JUI-LIN/Yuedu-reader) — that repository is the app itself (a Swift / CoreText reader); this one only ships catalogue modules for it.

Module repository for the iOS reading app **Yuedu Pro** (閱讀Pro / Yuedu).
Two catalogue modules: **9 Fanqie rankings** and **21 Qidian rankings**, public rankings only, no login — each entry carries title, author, cover, synopsis and genre.

## Modules

| | |
|:--|:--|
| **Fanqie** `daosearch.fanqie.rankings` | 9 charts: Reading / Recommendation / Peak / Dark Horse / New Books / Following / Reader / Completed / Gifts. Genre filter works on the Reading chart only; Recommendation, New Books, Following, Reader and Completed are single-page on the source site, so paging is not offered |
| **Qidian** `daosearch.qidian.rankings` | 21 charts: 7 male-oriented + 6 female-oriented (each with its own genre list) + Public New Author / New Author / Reader; plus 5 niche charts from 书荒雷达: Baimeng, Qianmeng, 100k Subscriptions, 10k First-day Subscriptions, Monthly-ticket Champion |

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

## Layout

| Path | Contents |
|:--|:--|
| `repo.json` | Repository index — the subscription URL points here; lists each module's id, version and file path |
| `fanqie-rankings.json` | Fanqie module (9 charts) |
| `qidian-rankings.json` | Qidian module (21 charts) |
| `README.md` / `README.zh-Hant.md` / `README.en.md` | Simplified Chinese, Traditional Chinese and English docs |
| `LICENSE` | MIT — covers the rule files in this repository only |
| `scripts/check_modules.py` | Daily health check: structural validation + live source probing |
| `.github/workflows/daily-check.yml` | Runs daily at 06:00 CST and opens an issue when something breaks |

## FAQ

<details>
<summary>Installed, but there is no “Check for updates” on the module page?</summary>

That happens when a module was imported *from a file* — such modules carry no subscription URL. Delete it and re-import from URL using the subscription address above.
</details>

<details>
<summary>The chart is empty or keeps loading?</summary>

The five 书荒雷达 charts come from an unstable server — retry after a few seconds. If a DaoSearch chart stays empty for long, Cloudflare may be blocking the request; try another network (Wi-Fi ↔ cellular).
</details>

<details>
<summary>Can I read the books here?</summary>

No. Both sources expose catalogue data only (title, synopsis, genre); pair the modules with a separate book source for chapter text.
</details>

## Known limitations

- Both sources expose **catalogue data only** — there is no chapter text.
- 书荒雷达 (`leida.lzys.cc`) is unstable; requests occasionally time out after 40 s and return nothing.
- DaoSearch sits behind Cloudflare; module requests already send a browser User-Agent and Accept-Language.
- Rankings are a snapshot at request time; modules cache for one hour.
- The daily check runs on GitHub servers and DaoSearch blocks datacenter IPs — those 25 charts therefore get structural checks only.

## About Yuedu

- App repository: [CHANG-JUI-LIN/Yuedu-reader](https://github.com/CHANG-JUI-LIN/Yuedu-reader)
- Website: [yuedureader.com](https://yuedureader.com)
- Module format docs: [docs/modules/README.md](https://github.com/CHANG-JUI-LIN/Yuedu-reader/blob/main/docs/modules/README.md) (Traditional Chinese — these modules follow it)
- Book-source (Legado format) guides: [docs/book-source](https://github.com/CHANG-JUI-LIN/Yuedu-reader/tree/main/docs/book-source)

## Notes

- All data belongs to the original sites (DaoSearch, 书荒雷达, Fanqie Novel, Qidian). This repository stores **conversion rules only** — a few JSON files — and contains no book content.
- Each module's `hosts` allow-list is limited to `daosearch.io`, `leida.lzys.cc`, `p3-novel.byteimg.com` and `bookcover.yuewen.com`.
- The code and rule files here are [MIT](LICENSE) licensed; the upstream app's licence and trademark terms live in its own `LICENSE` / `TRADEMARKS.md`.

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
