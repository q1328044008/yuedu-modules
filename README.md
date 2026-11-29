<p align="center">
  <strong>閱讀Pro 模組倉庫</strong><br>
  番茄 / 起点榜单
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
  <img src="https://img.shields.io/badge/%E6%A8%A1%E5%9D%97%E6%A0%BC%E5%BC%8F-3.0.2-blue" alt="模块格式 3.0.2">
  <img src="https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF%E8%AF%81-MIT-green" alt="MIT 许可证">
</p>

> 基于 [閱讀Pro · Yuedu-reader](https://github.com/CHANG-JUI-LIN/Yuedu-reader) 的模块格式编写 —— 那个仓库是 App 本体（Swift／CoreText 阅读器），本仓库只提供它的书目榜单模块。

给 iOS 阅读 App「閱讀Pro」用的模块仓库，内含两个书目模块：**番茄 9 个榜**、**起点 21 个榜**。
只读公开榜单，免登录；提供书名、作者、封面、简介、分类。

## 模块清单

| | |
|:--|:--|
| **番茄榜单** `daosearch.fanqie.rankings` | 9 个榜：阅读 / 推荐 / 巅峰 / 黑马 / 新书 / 追更 / 书友 / 完本 / 礼物。分类筛选只有「阅读榜」支持；推荐、新书、追更、书友、完本五个榜在网站端只有一页，因此不做翻页 |
| **起点榜单** `daosearch.qidian.rankings` | 21 个榜：男频 7 个 + 女频 6 个（分类各自对应男频／女频）+ 公众新书 / 新人新书 / 书友 3 个；另有书荒雷达 5 个竞品榜：百盟、千盟、十万均订、首订过万、月票第一 |

## 安装

<details>
<summary>点开看订阅地址</summary>

```
https://raw.githubusercontent.com/q1328044008/yuedu-modules/main/repo.json
```

备用地址（内容相同，走 jsDelivr CDN，偶尔会慢几小时才更新）：

```
https://cdn.jsdelivr.net/gh/q1328044008/yuedu-modules@main/repo.json
```

</details>

## 使用

1. 閱讀Pro → 资源库 ••• → **新增模块** → **从网址**
2. 粘贴订阅地址
3. 勾选要安装的模块（番茄榜单 / 起点榜单）
4. 以后在模块页按 **检查更新** 就能拿到新版

> 从「文件」导入的模块不带订阅地址，之后没法检查更新；要能更新请一律用网址导入。

也可以直接在 [Releases](https://github.com/q1328044008/yuedu-modules/releases) 下载单一模块文件，用「从文件」导入（这种方式没有自动更新）。

## 目录结构

| 路径 | 内容 |
|:--|:--|
| `repo.json` | 仓库索引，订阅地址指向它；列出两个模块的 id、版本与文件路径 |
| `fanqie-rankings.json` | 番茄榜单模块（9 个清单） |
| `qidian-rankings.json` | 起点榜单模块（21 个清单） |
| `README.md` / `README.zh-Hant.md` / `README.en.md` | 简体、繁体、英文说明 |
| `LICENSE` | MIT，仅覆盖本仓库的规则文件 |
| `scripts/check_modules.py` | 每日自检脚本：结构校验 + 源站实测 |
| `.github/workflows/daily-check.yml` | 每天北京时间 06:00 自动跑一次，出错自动开 Issue |

## 常见问题

<details>
<summary>导入后显示已安装，但模块页没有「检查更新」？</summary>

因为用「从文件」导入的模块不带订阅地址。把模块删掉，改用「从网址」+ 上面的订阅地址导入即可。
</details>

<details>
<summary>榜单是空的 / 一直转圈？</summary>

书荒雷达那 5 个榜的服务器不稳定，隔几秒重进；DaoSearch 的榜若长时间空白，可能是被 Cloudflare 拦了，换个网络（Wi-Fi ↔ 流量）再试。
</details>

<details>
<summary>能在这里直接看书吗？</summary>

不能。这两个源只有书目资料（书名、简介、分类），正文需要另配其他书源。
</details>

## 已知限制

- 这两个站只有**书目数据**，没有正文。点进去看得到书名、简介、分类，但读不了书。
- 书荒雷达（`leida.lzys.cc`）服务器本身不稳，偶尔 40 秒超时返回空白，隔几秒重进即可。
- DaoSearch 前面有 Cloudflare，模块的请求已自带浏览器 UA 与 Accept-Language。
- 榜单是网站当下的排名快照，模块会缓存 1 小时。
- 每日自检跑在 GitHub 服务器上，DaoSearch 会挡机房 IP，所以那 25 个榜只做结构检查、不做线上验证。

## 关于「閱讀Pro」

- App 仓库：[CHANG-JUI-LIN/Yuedu-reader](https://github.com/CHANG-JUI-LIN/Yuedu-reader)
- 官网：[yuedureader.com](https://yuedureader.com)
- 模块格式文档：[docs/modules/README.md](https://github.com/CHANG-JUI-LIN/Yuedu-reader/blob/main/docs/modules/README.md)（繁体中文，本仓库的模块就是照它写的）
- 来源配置（Legado 格式）指南：[docs/book-source](https://github.com/CHANG-JUI-LIN/Yuedu-reader/tree/main/docs/book-source)

## 说明

- 数据版权归原网站（DaoSearch、书荒雷达、番茄小说、起点中文网）所有；本仓库只存「转换规则」这几个 JSON 文件，**不包含任何书籍内容**。
- 模块的 `hosts` 白名单只开放了 `daosearch.io`、`leida.lzys.cc`、`p3-novel.byteimg.com`、`bookcover.yuewen.com` 四个主机。
- 本仓库的代码与规则文件采用 [MIT](LICENSE) 许可；上游 App 的许可证与商标条款见其仓库的 `LICENSE` / `TRADEMARKS.md`。

## 作者

**Hermes**（[Nous Research](https://nousresearch.com)）· 由 Hermes Agent 生成与维护

更新流程：改模块 → 提高 `version`（索引里同步）→ 上传 → 清 jsDelivr 缓存 → App 里按「检查更新」。

## Star History

<a href="https://www.star-history.com/?repos=q1328044008%2Fyuedu-modules&type=date&legend=top-left">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=q1328044008/yuedu-modules&type=date&theme=dark&legend=top-left" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=q1328044008/yuedu-modules&type=date&legend=top-left" />
   <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=q1328044008/yuedu-modules&type=date&legend=top-left" />
 </picture>
</a>
