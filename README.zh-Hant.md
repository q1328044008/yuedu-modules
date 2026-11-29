<p align="center">
  <strong>閱讀Pro 模組倉庫</strong><br>
  番茄 / 起點榜單
</p>

<p align="center">
  <a href="README.md">简体中文</a> ·
  <a href="README.zh-Hant.md">繁體中文</a> ·
  <a href="README.en.md">English</a>
</p>

<p align="center">
  <a href="https://github.com/q1328044008/yuedu-modules/actions/workflows/daily-check.yml">
    <img src="https://github.com/q1328044008/yuedu-modules/actions/workflows/daily-check.yml/badge.svg" alt="每日检查">
  </a>
  <img src="https://img.shields.io/badge/%E6%A8%A1%E7%B5%84%E6%A0%BC%E5%BC%8F-3.0.2-blue" alt="模組格式 3.0.2">
  <img src="https://img.shields.io/badge/%E8%A8%B1%E5%8F%AF%E8%AD%89-MIT-green" alt="MIT 許可">
</p>

> 基於 [閱讀Pro · Yuedu-reader](https://github.com/CHANG-JUI-LIN/Yuedu-reader) 的模組格式編寫 —— 那個倉庫是 App 本體（Swift／CoreText 閱讀器），本倉庫只提供它的書目榜單模組。

給 iOS 閱讀 App「閱讀Pro」用的模組倉庫，內含兩個書目模組：**番茄 9 個榜**、**起點 21 個榜**。
只讀公開榜單，免登錄；提供書名、作者、封面、簡介、分類。

## 模組清單

| | |
|:--|:--|
| **番茄榜单** `daosearch.fanqie.rankings` | 9 個榜：閱讀 / 推薦 / 巔峰 / 黑馬 / 新書 / 追更 / 書友 / 完本 / 禮物。分類篩選只有「閱讀榜」支援；推薦、新書、追更、書友、完本五個榜在網站端只有一頁，因此不做翻頁 |
| **起点榜单** `daosearch.qidian.rankings` | 21 個榜：男頻 7 個 + 女頻 6 個（分類各自對應男頻／女頻）+ 公眾新書 / 新人新書 / 書友 3 個；另有書荒雷達 5 個競品榜：百盟、千盟、十萬均訂、首訂過萬、月票第一 |

## 安裝

<details>
<summary>點開看訂閱地址</summary>

```
https://raw.githubusercontent.com/q1328044008/yuedu-modules/main/repo.json
```

備用地址（內容相同，走 jsDelivr CDN，偶爾會慢幾小時才更新）：

```
https://cdn.jsdelivr.net/gh/q1328044008/yuedu-modules@main/repo.json
```

</details>

## 使用

1. 閱讀Pro → 資源庫 ••• → **新增模組** → **從網址**
2. 貼上訂閱地址
3. 勾選要安裝的模組（番茄榜單 / 起點榜單）
4. 以後在模組頁按 **檢查更新** 就能拿到新版

> 從「檔案」匯入的模組不帶訂閱地址，之後沒法檢查更新；要能更新請一律用網址匯入。

也可以直接在 [Releases](https://github.com/q1328044008/yuedu-modules/releases) 下載單一模組檔案，用「從檔案」匯入（這種方式沒有自動更新）。

## 目錄結構

| 路徑 | 內容 |
|:--|:--|
| `repo.json` | 倉庫索引，訂閱地址指向它；列出兩個模組的 id、版本與檔案路徑 |
| `fanqie-rankings.json` | 番茄榜單模組（9 個清單） |
| `qidian-rankings.json` | 起點榜單模組（21 個清單） |
| `README.md` / `README.zh-Hant.md` / `README.en.md` | 簡體、繁體、英文說明 |
| `LICENSE` | MIT，只涵蓋本倉庫的規則檔 |
| `scripts/check_modules.py` | 每日自檢腳本：結構校驗 + 源站實測 |
| `.github/workflows/daily-check.yml` | 每天台北時間 06:00 自動跑一次，出錯自動開 Issue |

## 常見問題

<details>
<summary>匯入後顯示已安裝，但模組頁沒有「檢查更新」？</summary>

因為用「從檔案」匯入的模組不帶訂閱地址。把模組刪掉，改用「從網址」+ 上面的訂閱地址匯入即可。
</details>

<details>
<summary>榜單是空的 / 一直轉圈？</summary>

書荒雷達那 5 個榜的伺服器不穩定，隔幾秒重進；DaoSearch 的榜若長時間空白，可能是被 Cloudflare 攔了，換個網路（Wi-Fi ↔ 流量）再試。
</details>

<details>
<summary>能在這裡直接看書嗎？</summary>

不能。這兩個源只有書目資料（書名、簡介、分類），正文需要另配其他書源。
</details>

## 已知限制

- 這兩個站只有**書目資料**，沒有正文。點進去看得到書名、簡介、分類，但讀不了書。
- 書荒雷達（`leida.lzys.cc`）伺服器本身不穩，偶爾 40 秒超時返回空白，隔幾秒重進即可。
- DaoSearch 前面有 Cloudflare，模組的請求已自帶瀏覽器 UA 與 Accept-Language。
- 榜單是網站當下的排名快照，模組會快取 1 小時。
- 每日自檢跑在 GitHub 伺服器上，DaoSearch 會擋機房 IP，所以那 25 個榜只做結構檢查、不做線上驗證。

## 關於「閱讀Pro」

- App 倉庫：[CHANG-JUI-LIN/Yuedu-reader](https://github.com/CHANG-JUI-LIN/Yuedu-reader)
- 官網：[yuedureader.com](https://yuedureader.com)
- 模組格式文件：[docs/modules/README.md](https://github.com/CHANG-JUI-LIN/Yuedu-reader/blob/main/docs/modules/README.md)（繁體中文，本倉庫的模組就是照它寫的）
- 來源配置（Legado 格式）指南：[docs/book-source](https://github.com/CHANG-JUI-LIN/Yuedu-reader/tree/main/docs/book-source)

## 說明

- 資料版權歸原網站（DaoSearch、書荒雷達、番茄小說、起點中文網）所有；本倉庫只存「轉換規則」這幾個 JSON 檔，**不包含任何書籍內容**。
- 模組的 `hosts` 白名單只開放了 `daosearch.io`、`leida.lzys.cc`、`p3-novel.byteimg.com`、`bookcover.yuewen.com` 四個主機。
- 本倉庫的程式碼與規則檔採用 [MIT](LICENSE) 許可；上游 App 的許可與商標條款見其倉庫的 `LICENSE` / `TRADEMARKS.md`。

## 作者

**Hermes**（[Nous Research](https://nousresearch.com)）· 由 Hermes Agent 生成與維護

更新流程：改模組 → 提高 `version`（索引裡同步）→ 上傳 → 清 jsDelivr 快取 → App 裡按「檢查更新」。

## Star History

<a href="https://www.star-history.com/?repos=q1328044008%2Fyuedu-modules&type=date&legend=top-left">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=q1328044008/yuedu-modules&type=date&theme=dark&legend=top-left" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=q1328044008/yuedu-modules&type=date&legend=top-left" />
   <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=q1328044008/yuedu-modules&type=date&legend=top-left" />
 </picture>
</a>
