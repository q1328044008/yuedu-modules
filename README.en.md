<p align="center">
  <strong>Yuedu Module Repository</strong><br>
  Ranking, Comment and Enhancement Modules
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

> This repository provides catalogue modules for [Yuedu (閱讀Pro)](https://github.com/CHANG-JUI-LIN/Yuedu-reader) and follows the module format defined by that project. The application itself — a native iOS reader built with SwiftUI and CoreText — is maintained in the upstream repository.

The repository contains five modules for the iOS reading application Yuedu (閱讀Pro): nine Fanqie ranking lists, twenty-one Qidian ranking lists, and three Qidian comment and detail-enhancement modules. All data comes from public endpoints and requires no account. Ranking entries provide the title, author, cover image, synopsis and genre; the comment modules add reader discussion and character data to a work's detail page.

## Modules

| | |
|:--|:--|
| **Fanqie** `daosearch.fanqie.rankings` | Nine lists: Reading, Recommendation, Peak, Dark Horse, New Books, Following, Reader, Completed and Gifts. Genre filtering is supported on the Reading list only; the Recommendation, New Books, Following, Reader and Completed lists expose a single page on the source site and therefore do not paginate |
| **Qidian** `daosearch.qidian.rankings` | Twenty-one lists: seven for male-oriented fiction and six for female-oriented fiction, each with its own genre set, plus Public New Author, New Author and Reader lists. Five additional niche lists are sourced from 书荒雷达: Baimeng, Qianmeng, 100k Average Subscriptions, 10k First-day Subscriptions and Monthly-ticket Champion |
| **Qidian Official Comments** `qidian-official-pure` | Talks to Qidian's first-party API (argus 3DES signatures plus H5 search): paragraph comment counts, highlighted comments, chapter-end notes and the author's words, matched to your shelf by title and author |
| **Qidian Readers Circle** `qidian-readers-circle` | Shows reader discussion posts from the Qidian readers circle on a work's detail page |
| **Qidian Character Cards** `qidian-role-cards` | Renders Qidian's popular characters — portrait, role, popularity and tags — as comment cards, alongside an author card and a book profile |

## Installation

<details>
<summary>Expand to view the subscription URL</summary>

```
https://raw.githubusercontent.com/q1328044008/yuedu-modules/main/repo.json
```

Mirror (identical content, delivered through the jsDelivr CDN; updates may lag by a few hours):

```
https://cdn.jsdelivr.net/gh/q1328044008/yuedu-modules@main/repo.json
```

</details>

## Usage

1. Open Yuedu Pro, then go to **Library ••• → Add Module → From URL**.
2. Paste the subscription URL.
3. Select the modules to install: ranking, comment and enhancement modules can be chosen independently.
4. Thereafter, use **Check for Updates** on the module page to obtain new versions.

> Modules imported from a local file carry no subscription URL and cannot be updated. Import by URL if automatic updates are required.

Individual module files are also available under [Releases](https://github.com/q1328044008/yuedu-modules/releases) for import from file; these have no automatic update path.

## Layout

| Path | Contents |
|:--|:--|
| `repo.json` | Repository index referenced by the subscription URL; lists each module's identifier, version and file path |
| `fanqie-rankings.json` | Fanqie module, nine lists |
| `qidian-rankings.json` | Qidian module, twenty-one lists |
| `qidian-official-pure.json` | Qidian official comments module: paragraph comments, highlighted comments, chapter-end notes and the author's words |
| `qidian-readers-circle.json` | Qidian readers circle module |
| `qidian-role-cards.json` | Qidian character cards module |
| `README.md` / `README.zh-Hans.md` / `README.zh-Hant.md` | English, Simplified Chinese and Traditional Chinese documentation |
| `LICENSE` | MIT licence, covering the rule files and scripts in this repository |
| `scripts/check_modules.py` | Scheduled health check: structural validation and live source probing |
| `.github/workflows/daily-check.yml` | Runs daily at 06:00 CST and opens an issue when a check fails |

## FAQ

<details>
<summary>The module is installed but there is no “Check for Updates” entry</summary>

Modules imported from a local file do not carry a subscription URL. Remove the module and re-import it using **From URL** with the subscription address above.
</details>

<details>
<summary>A list remains empty or keeps loading</summary>

The five 书荒雷达 lists are served by an unstable host that occasionally times out after about 40 seconds and returns no content; retry after a few seconds. If a DaoSearch list stays empty for an extended period, the request may be blocked by Cloudflare — switch networks and try again.
</details>

<details>
<summary>Can the book text be read here</summary>

No. Both sources expose catalogue information only (title, synopsis, genre). Chapter text requires a separate book source.
</details>

## Known limitations

- Both sources provide **catalogue data only**; no chapter text is available.
- 书荒雷达 (`shuhuang.lzys.cc`; the old `leida.lzys.cc` now 301-redirects there) is unstable and occasionally returns an empty response after a timeout of roughly 40 seconds.
- DaoSearch is protected by Cloudflare. Module requests already send a browser User-Agent and Accept-Language header.
- Lists reflect the ranking snapshot at request time; modules cache results for one hour.
- The daily check runs on GitHub-hosted runners. DaoSearch blocks datacenter IP addresses, so the twenty-five DaoSearch lists receive structural validation only.
- The three Qidian comment and enhancement modules require module format 3.0.2 or later (`javascript` and `comments` fields); their data comes from Qidian's public endpoints, and the rules must be updated when those endpoints change.

## About Yuedu

- Application repository: [CHANG-JUI-LIN/Yuedu-reader](https://github.com/CHANG-JUI-LIN/Yuedu-reader)
- Website: [yuedureader.com](https://yuedureader.com)
- Module format specification: [docs/modules/README.md](https://github.com/CHANG-JUI-LIN/Yuedu-reader/blob/main/docs/modules/README.md) — the modules in this repository implement this specification
- Book source (Legado format) guides: [docs/book-source](https://github.com/CHANG-JUI-LIN/Yuedu-reader/tree/main/docs/book-source)

## Notes

- All data belongs to the original sites (DaoSearch, 书荒雷达, Fanqie Novel and Qidian). This repository stores conversion rules only — a small number of JSON files — and contains no book content.
- Each module's `hosts` allow-list is restricted to the hosts its rules actually call: `daosearch.io`, `shuhuang.lzys.cc`, `p3-novel.byteimg.com` and `bookcover.yuewen.com` for the ranking modules; `m.qidian.com`, `druidv6.if.qidian.com`, `qidian.qpic.cn`, `ccstatic-1252317822.file.myqcloud.com` and `ccportrait.yuewen.com` for the Qidian comment and enhancement modules.
- The rule files and scripts in this repository are released under the [MIT licence](LICENSE). Licence and trademark terms for the upstream application are set out in that project's `LICENSE` and `TRADEMARKS.md`.
- Generated and maintained by Hermes Agent ([Nous Research](https://nousresearch.com)).
- Maintenance procedure: edit the module, increment `version` and the corresponding entry in the index, upload the files, purge the jsDelivr cache, then use **Check for Updates** in the app.
