# 域名绑定操作说明（需人工完成一次）

站点已上线并部署完成，现在只差一个自定义域名。

## 为什么不能自动完成

本机 Cloudflare OAuth token 的权限范围是：

```
user:read, offline_access, account:read, workers:write, workers_kv:write,
workers_routes:write, workers_scripts:write, workers_tail:read, d1:write,
pages:write, zone:read, ssl_certs:write, ai:write, ...
```

有 `zone:read`（能看 zone），**没有 `dns:write` / `zone:write`**（不能改 DNS 记录）。
实测 `POST /zones/{id}/dns_records` 返回 403。

Pages 项目已经通过 API 绑好了三个自定义域，状态是 `pending`，
`verification_data.error_message` = `CNAME record not set` —— 只差那条 DNS 记录。

## 方案 A（推荐）：先加子域，今天就能用

`puzzleflash.com` 是你账户里已有的 zone，其中**没有任何圣诞相关页面**，
不存在关键词自相残杀；而且它是浏览器休闲游戏站，垂直方向完全吻合。

**要做的操作**（Cloudflare 面板 → puzzleflash.com → DNS → Add record）：

| Type | Name | Target | Proxy |
|---|---|---|---|
| CNAME | `christmas` | `christmas-75l.pages.dev` | **DNS only（灰云）** |

加完等 1–3 分钟，Pages 那边会自动把 `christmas.puzzleflash.com` 标成 active，
证书自动签发。之后 http/https 都通，canonical、sitemap、llms.txt 里写的
`https://christmas.puzzleflash.com/` 就和真实地址完全一致，不用再改任何东西。

> 必须是灰云（DNS only）。橙云会让 Pages 的归属校验过不去。

## 方案 B：注册独立域名（品牌更好，但要花钱 + 等解析）

RDAP 实测这几个仍然可注册：

| 域名 | CF 注册价 | 续费 |
|---|---|---|
| christmasgames.lol | $25.20 | $25.20/年 |
| christmasgames.fun | $4.99 首年 | $30.20/年 |
| christmasplay.fun | $4.99 首年 | $30.20/年 |
| christmasgames.io | 按 CF 价 | — |

**要做的操作**：
1. 在 Cloudflare Registrar 买域名（用你 CF 账户里的付款方式）
2. 新建 zone，加一条 CNAME：`christmas` → `christmas-75l.pages.dev`（灰云）
3. 告诉我域名，我改 `tools/site_config.py` 一行 → 重跑流水线 → push

因为域名是配置在 `tools/site_config.py` 里的，换域名 = 改一行 + 重跑构建，
145 处硬编码已经全部收敛到这一个文件。

## 方案 C：先用 pages.dev 顶上

`https://christmas-75l.pages.dev` 现在就是完整可用的线上站：
21 个路径全 200、真 404 页、统计已通、导流已上线。

唯一问题是 canonical 写的是 `christmas.puzzleflash.com`，
如果长期用 pages.dev，需要把 `tools/site_config.py` 里的 `SITE` 改成
`https://christmas-75l.pages.dev` 再重跑一次。

## 已经完成的部分（不需要你做任何事）

- GitHub 仓库 `jiangliuliuliu6-ops/christmas`，CF Pages 项目 `christmas`
- 4 个自建游戏 + 倒计时工具页 + about/contact/privacy/terms + 真 404 页
- SEO 基座：canonical / hreflang / OG / Twitter Card / JSON-LD（WebSite + ItemList + VideoGame + FAQPage + WebApplication）
- Adsterra Social Bar + banner 全部页面接入，`data-cfasync="false"`，每页只加载一次
- 统计走 `data.1back.link`（Plausible v1，页面 snippet 里的 `data-api` 为 `/api/send`）
- 26 个现有站共 952 个页面挂了低调导流入口（dofollow + 新窗口 + 页脚小字）
- IndexNow key 已生成并发布在 `/indexnow-key.txt`
