<p align="center">
  <strong>閱讀Pro 模組倉庫</strong><br>
  番茄與起點榜單模組
</p>

<p align="center">
  <a href="README.zh-Hans.md">简体中文</a> ·
  <a href="README.zh-Hant.md">繁體中文</a> ·
  <a href="README.md">English</a>
</p>

<p align="center">
  <a href="https://github.com/q1328044008/yuedu-modules/actions/workflows/daily-check.yml">
    <img src="https://github.com/q1328044008/yuedu-modules/actions/workflows/daily-check.yml/badge.svg" alt="每日檢查">
  </a>
  <img src="https://img.shields.io/badge/%E6%A8%A1%E7%B5%84%E6%A0%BC%E5%BC%8F-3.0.2-blue" alt="模組格式 3.0.2">
  <img src="https://img.shields.io/badge/%E8%A8%B1%E5%8F%AF%E8%AD%89-MIT-green" alt="MIT 許可">
</p>

> 本倉庫為 [閱讀Pro（Yuedu-reader）](https://github.com/CHANG-JUI-LIN/Yuedu-reader) 提供目錄模組，遵循該專案定義的模組格式。應用本體（以 SwiftUI 與 CoreText 實作的 iOS 閱讀器）由上游倉庫維護。

本倉庫為 iOS 閱讀應用「閱讀Pro」提供兩個目錄模組：番茄榜單九項、起點榜單二十一項。所有榜單皆為公開資料，無須登入；每筆紀錄包含書名、作者、封面、簡介與分類。

## 模組清單

| | |
|:--|:--|
| **番茄榜單** `daosearch.fanqie.rankings` | 九項榜單：閱讀、推薦、巔峰、黑馬、新書、追更、書友、完本、禮物。分類篩選僅於「閱讀榜」提供；推薦、新書、追更、書友、完本五項榜單在來源網站僅有一頁，因此不提供翻頁 |
| **起點榜單** `daosearch.qidian.rankings` | 二十一項榜單：男頻七項、女頻六項（各自配有獨立的分類選項），另含公眾新書、新人新書、書友三項；此外取自書荒雷達的五項專項榜單：百盟、千盟、十萬均訂、首訂過萬、月票第一 |

## 安裝

<details>
<summary>展開查看訂閱網址</summary>

```
https://raw.githubusercontent.com/q1328044008/yuedu-modules/main/repo.json
```

備用網址（內容相同，經 jsDelivr CDN 分送，更新可能延遲數小時）：

```
https://cdn.jsdelivr.net/gh/q1328044008/yuedu-modules@main/repo.json
```

</details>

## 使用

1. 開啟閱讀Pro，依序進入 **資源庫 ••• → 新增模組 → 從網址**。
2. 貼上上述訂閱網址。
3. 勾選需要安裝的模組（番茄榜單、起點榜單，或兩者）。
4. 此後可於模組頁使用 **檢查更新** 取得新版本。

> 以「從檔案」方式匯入的模組不帶訂閱網址，無法檢查更新。如需自動更新，請改以網址匯入。

亦可於 [Releases](https://github.com/q1328044008/yuedu-modules/releases) 下載單一模組檔案並以「從檔案」方式匯入，該方式不提供自動更新。

## 目錄結構

| 路徑 | 內容 |
|:--|:--|
| `repo.json` | 倉庫索引，訂閱網址指向此檔；列出各模組的識別碼、版本與檔案路徑 |
| `fanqie-rankings.json` | 番茄榜單模組，含九項榜單 |
| `qidian-rankings.json` | 起點榜單模組，含二十一項榜單 |
| `README.md` / `README.zh-Hans.md` / `README.zh-Hant.md` | 英文、簡體中文與繁體中文說明 |
| `LICENSE` | MIT 許可，僅涵蓋本倉庫的規則檔與腳本 |
| `scripts/check_modules.py` | 定時健康檢查腳本：結構校驗與來源網站實測 |
| `.github/workflows/daily-check.yml` | 每日台北時間 06:00 執行，檢查失敗時自動建立 Issue |

## 常見問題

<details>
<summary>模組已安裝，但模組頁沒有「檢查更新」入口</summary>

以「從檔案」方式匯入的模組不帶訂閱網址。請刪除該模組，改以「從網址」貼上上述訂閱網址重新匯入。
</details>

<details>
<summary>榜單長時間為空或持續載入</summary>

書荒雷達的五項榜單由不穩定的伺服器提供，偶發約 40 秒逾時並回傳空內容，建議間隔數秒後重試。DaoSearch 的榜單若長時間無內容，可能是請求遭 Cloudflare 攔截，可切換網路後重試。
</details>

<details>
<summary>能否直接閱讀正文</summary>

不支援。兩個資料來源僅提供書目資訊（書名、簡介、分類），正文需另行設定來源。
</details>

## 已知限制

- 兩個資料來源僅提供**書目資訊**，不含正文內容。
- 書荒雷達（`leida.lzys.cc`）服務不穩定，偶發約 40 秒逾時後回傳空內容。
- DaoSearch 部署於 Cloudflare 之後，模組請求已附帶瀏覽器 User-Agent 與 Accept-Language 標頭。
- 榜單為請求當下的排名快照，模組快取一小時。
- 定時檢查執行於 GitHub 託管環境。DaoSearch 會攔截資料中心 IP，因此其中二十五項榜單僅執行結構校驗。

## 關於「閱讀Pro」

- 應用倉庫：[CHANG-JUI-LIN/Yuedu-reader](https://github.com/CHANG-JUI-LIN/Yuedu-reader)
- 官方網站：[yuedureader.com](https://yuedureader.com)
- 模組格式文件：[docs/modules/README.md](https://github.com/CHANG-JUI-LIN/Yuedu-reader/blob/main/docs/modules/README.md) — 本倉庫的模組即依此規範實作
- 來源設定（Legado 格式）指南：[docs/book-source](https://github.com/CHANG-JUI-LIN/Yuedu-reader/tree/main/docs/book-source)

## 說明

- 資料版權歸原網站（DaoSearch、書荒雷達、番茄小說、起點中文網）所有。本倉庫僅儲存轉換規則，即若干 JSON 檔，不包含任何書籍內容。
- 各模組的 `hosts` 白名單僅開放 `daosearch.io`、`leida.lzys.cc`、`p3-novel.byteimg.com` 與 `bookcover.yuewen.com` 四個主機。
- 本倉庫的規則檔與腳本採用 [MIT 許可](LICENSE)。上游應用的許可與商標條款以該專案倉庫中的 `LICENSE` 與 `TRADEMARKS.md` 為準。

## 作者

**Hermes**（[Nous Research](https://nousresearch.com)），由 Hermes Agent 產生與維護。

維護流程：修改模組 → 提高 `version` 並同步索引中的版本號 → 上傳檔案 → 清除 jsDelivr 快取 → 於應用程式內執行「檢查更新」。

## Star History

<a href="https://www.star-history.com/?repos=q1328044008%2Fyuedu-modules&type=date&legend=top-left">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=q1328044008/yuedu-modules&type=date&theme=dark&legend=top-left" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=q1328044008/yuedu-modules&type=date&legend=top-left" />
   <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=q1328044008/yuedu-modules&type=date&legend=top-left" />
 </picture>
</a>
