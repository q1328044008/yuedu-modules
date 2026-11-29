<p align="center">
  <strong>阅读Pro 模块仓库</strong><br>
  番茄与起点榜单模块
</p>

<p align="center">
  <a href="README.zh-Hans.md">简体中文</a> ·
  <a href="README.zh-Hant.md">繁體中文</a> ·
  <a href="README.md">English</a>
</p>

<p align="center">
  <a href="https://github.com/q1328044008/yuedu-modules/actions/workflows/daily-check.yml">
    <img src="https://github.com/q1328044008/yuedu-modules/actions/workflows/daily-check.yml/badge.svg" alt="每日检查">
  </a>
  <img src="https://img.shields.io/badge/%E6%A8%A1%E5%9D%97%E6%A0%BC%E5%BC%8F-3.0.2-blue" alt="模块格式 3.0.2">
  <img src="https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF%E8%AF%81-MIT-green" alt="MIT 许可证">
</p>

> 本仓库为 [阅读Pro（Yuedu-reader）](https://github.com/CHANG-JUI-LIN/Yuedu-reader) 提供目录模块，遵循该项目定义的模块格式。应用本体（基于 SwiftUI 与 CoreText 的 iOS 阅读器）由上游仓库维护。

本仓库为 iOS 阅读应用「阅读Pro」提供两个目录模块：番茄榜单九项、起点榜单二十一项。所有榜单均为公开数据，无需登录；每条记录包含书名、作者、封面、简介与分类。

## 模块清单

| | |
|:--|:--|
| **番茄榜单** `daosearch.fanqie.rankings` | 九项榜单：阅读、推荐、巅峰、黑马、新书、追更、书友、完本、礼物。分类筛选仅在「阅读榜」提供；推荐、新书、追更、书友、完本五项榜单在源站仅有一页，因此不提供翻页 |
| **起点榜单** `daosearch.qidian.rankings` | 二十一项榜单：男频七项、女频六项（各自配有独立的分类项），另含公众新书、新人新书、书友三项；此外取自书荒雷达的五项专项榜单：百盟、千盟、十万均订、首订过万、月票第一 |

## 安装

<details>
<summary>展开查看订阅地址</summary>

```
https://raw.githubusercontent.com/q1328044008/yuedu-modules/main/repo.json
```

备用地址（内容相同，经 jsDelivr CDN 分发，更新可能滞后数小时）：

```
https://cdn.jsdelivr.net/gh/q1328044008/yuedu-modules@main/repo.json
```

</details>

## 使用

1. 打开阅读Pro，依次进入 **资源库 ••• → 新增模块 → 从网址**。
2. 粘贴上述订阅地址。
3. 勾选需要安装的模块（番茄榜单、起点榜单，或两者）。
4. 此后可在模块页使用 **检查更新** 获取新版本。

> 以「从文件」方式导入的模块不携带订阅地址，无法检查更新。如需自动更新，请改为通过网址导入。

也可在 [Releases](https://github.com/q1328044008/yuedu-modules/releases) 下载单个模块文件并以「从文件」方式导入，该方式不提供自动更新。

## 目录结构

| 路径 | 内容 |
|:--|:--|
| `repo.json` | 仓库索引，订阅地址指向该文件；列出各模块的标识、版本与文件路径 |
| `fanqie-rankings.json` | 番茄榜单模块，含九项榜单 |
| `qidian-rankings.json` | 起点榜单模块，含二十一项榜单 |
| `README.md` / `README.zh-Hans.md` / `README.zh-Hant.md` | 英文、简体中文与繁体中文说明 |
| `LICENSE` | MIT 许可证，仅覆盖本仓库的规则文件与脚本 |
| `scripts/check_modules.py` | 定时健康检查脚本：结构校验与源站实测 |
| `.github/workflows/daily-check.yml` | 每日北京时间 06:00 运行，检查失败时自动创建 Issue |

## 常见问题

<details>
<summary>模块已安装，但模块页没有「检查更新」入口</summary>

以「从文件」方式导入的模块不携带订阅地址。请删除该模块，改用「从网址」并粘贴上述订阅地址重新导入。
</details>

<details>
<summary>榜单长时间为空或持续加载</summary>

书荒雷达的五项榜单由不稳定的服务端提供，偶发约 40 秒超时并返回空内容，建议间隔数秒后重试。DaoSearch 的榜单若长时间无内容，可能是请求被 Cloudflare 拦截，可切换网络后重试。
</details>

<details>
<summary>能否直接阅读正文</summary>

不支持。两个数据源仅提供书目信息（书名、简介、分类），正文需另行配置书源。
</details>

## 已知限制

- 两个数据源仅提供**书目信息**，不含正文内容。
- 书荒雷达（`leida.lzys.cc`）服务不稳定，偶发约 40 秒超时后返回空内容。
- DaoSearch 部署于 Cloudflare 之后，模块请求已附带浏览器 User-Agent 与 Accept-Language 标头。
- 榜单为请求时刻的排名快照，模块缓存一小时。
- 定时检查运行于 GitHub 托管环境。DaoSearch 会拦截数据中心 IP，因此其中二十五个榜单仅执行结构校验。

## 关于「阅读Pro」

- 应用仓库：[CHANG-JUI-LIN/Yuedu-reader](https://github.com/CHANG-JUI-LIN/Yuedu-reader)
- 官方网站：[yuedureader.com](https://yuedureader.com)
- 模块格式文档：[docs/modules/README.md](https://github.com/CHANG-JUI-LIN/Yuedu-reader/blob/main/docs/modules/README.md) — 本仓库的模块即按此规范实现
- 来源配置（Legado 格式）指南：[docs/book-source](https://github.com/CHANG-JUI-LIN/Yuedu-reader/tree/main/docs/book-source)

## 说明

- 数据版权归原网站（DaoSearch、书荒雷达、番茄小说、起点中文网）所有。本仓库仅存储转换规则，即若干 JSON 文件，不包含任何书籍内容。
- 各模块的 `hosts` 白名单仅开放 `daosearch.io`、`leida.lzys.cc`、`p3-novel.byteimg.com` 与 `bookcover.yuewen.com` 四个主机。
- 本仓库的规则文件与脚本采用 [MIT 许可证](LICENSE)。上游应用的许可与商标条款以该项目仓库中的 `LICENSE` 与 `TRADEMARKS.md` 为准。

## 作者

**Hermes**（[Nous Research](https://nousresearch.com)），由 Hermes Agent 生成与维护。

维护流程：修改模块 → 提高 `version` 并同步索引中的版本号 → 上传文件 → 清理 jsDelivr 缓存 → 在应用内执行「检查更新」。

## Star History

<a href="https://www.star-history.com/?repos=q1328044008%2Fyuedu-modules&type=date&legend=top-left">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=q1328044008/yuedu-modules&type=date&theme=dark&legend=top-left" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=q1328044008/yuedu-modules&type=date&legend=top-left" />
   <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=q1328044008/yuedu-modules&type=date&legend=top-left" />
 </picture>
</a>
