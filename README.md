# 阅读Pro 模块仓库 · 番茄 / 起点榜单

[![每日检查](https://github.com/q1328044008/yuedu-modules/actions/workflows/daily-check.yml/badge.svg)](https://github.com/q1328044008/yuedu-modules/actions/workflows/daily-check.yml)

**简体中文** · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

给 iOS 阅读 App「阅读Pro」用的模块仓库，内含两个书目模块：**番茄 9 个榜**、**起点 21 个榜**。
只读公开榜单，免登录；提供书名、作者、封面、简介、分类。

## 模块清单

| 模块 | 榜单数 | 数据来源 | 说明 |
|------|-------|----------|------|
| 番茄榜单 `daosearch.fanqie.rankings` | 9 | DaoSearch | 阅读 / 推荐 / 巅峰 / 黑马 / 新书 / 追更 / 书友 / 完本 / 礼物。分类筛选只有「阅读榜」支持；推荐、新书、追更、书友、完本五个榜在网站端只有一页，因此不做翻页 |
| 起点榜单 `daosearch.qidian.rankings` | 21 | DaoSearch + 书荒雷达 | 男频 7 个榜 + 女频 6 个榜（分类各自对应男频／女频）+ 公众新书 / 新人新书 / 书友 3 榜；另有书荒雷达 5 个竞品榜：百盟、千盟、十万均订、首订过万、月票第一 |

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

1. 阅读Pro → 资源库 ••• → **新增模块** → **从网址**
2. 粘贴订阅地址
3. 勾选要安装的模块（番茄榜单 / 起点榜单）
4. 以后在模块页按 **检查更新** 就能拿到新版

> 从「文件」导入的模块不带订阅地址，之后没法检查更新；要能更新请一律用网址导入。

也可以直接在 [Releases](https://github.com/q1328044008/yuedu-modules/releases) 下载单一模块文件，用「从文件」导入（这种方式没有自动更新）。

## 文件

| 文件 | 内容 |
|------|------|
| `repo.json` | 仓库索引，订阅地址指向它 |
| `fanqie-rankings.json` | 番茄榜单模块 |
| `qidian-rankings.json` | 起点榜单模块 |
| `scripts/check_modules.py` | 每日自检脚本（GitHub Actions 会跑） |
| `.github/workflows/daily-check.yml` | 每天 06:00 的自动检查 |

## 常见问题

<details>
<summary>导入后显示已安装，但模块页没有「检查更新」？</summary>

因为用「从文件」导入的模块不带订阅地址。把模块删掉，改用「从网址」+ 上面的订阅地址导入即可。
</details>

<details>
<summary>榜单是空的 / 一直转圈？</summary>

书荒雷达那 5 个榜的服务器不稳定，隔几秒重进；DaoSearch 的榜若长时间空白，可能是被 Cloudflare 拦了，换网络（如 Wi-Fi ↔ 流量）再试。
</details>

<details>
<summary>能在这里直接看书吗？</summary>

不能。这两个源只有书目资料（书名、简介、分类），正文需要另配其他书源。
</details>
## 已知限制

- 这两个站只有**书目数据**，没有正文。点进去看得到书名、简介、分类，但读不了书——正文需要另配其他书源。
- 书荒雷达（`leida.lzys.cc`）服务器本身不稳，偶尔 40 秒超时返回空白，隔几秒重进即可。
- DaoSearch 前面有 Cloudflare，模块的请求已自带浏览器 UA 与 Accept-Language。
- 榜单是网站当下的排名快照，模块会缓存 1 小时。
- 每日自检跑在 GitHub 服务器上，DaoSearch 会挡机房 IP，所以那 25 个榜只做结构检查、不做线上验证。

## 说明

- 数据版权归原网站（DaoSearch、书荒雷达、番茄小说、起点中文网）所有；本仓库只存「转换规则」这几个 JSON 文件，**不包含任何书籍内容**。
- 模块格式遵循[阅读模块开发文档](https://github.com/CHANG-JUI-LIN/Yuedu-reader/blob/main/docs/modules/README.md)。
- 模块的 `hosts` 白名单只开放了 `daosearch.io`、`leida.lzys.cc`、`p3-novel.byteimg.com`、`bookcover.yuewen.com` 四个主机。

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
