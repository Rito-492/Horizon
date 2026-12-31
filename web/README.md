# Horizon 独立前端（Astro）

Horizon 独立资讯站点的纯静态 Astro 前端，与 Python 后端同仓库维护。GitHub Pages 发布工作流（`.github/workflows/deploy-docs.yml`）直接从本目录构建产物，并将 `api/v1/`、`downloads/horizon-skill.zip` 与 `assets/horizon-api.d.ts` 一并打包到 `web/dist/`；旧 Jekyll 站点文件已移除，`docs/` 仅保留项目文档与 `horizon-api.d.ts`。

## 环境要求

- Node.js >= 22.23.4
- npm

## 本地开发与预览

从仓库根目录执行以下命令准备本地归档快照（若缺少远端跟踪分支，先执行 `git fetch origin digest-history:refs/remotes/origin/digest-history`）：

```sh
git archive origin/digest-history digests | tar -x -C web
cd web
npm ci
npm run dev
```

访问 `http://localhost:4321/Horizon/`。

生产构建与预览：

```sh
npm run build
npm run preview
```

## 环境变量

| 变量              | 默认值                       | 说明                                             |
| ----------------- | ---------------------------- | ------------------------------------------------ |
| `HORIZON_SITE`    | `https://rito-492.github.io` | 站点 origin（自定义域名部署时修改）              |
| `HORIZON_BASE`    | `/Horizon/`                  | 站点子路径（绑定自定义域名根路径时设为 `/`）     |
| `HORIZON_DIGESTS` | `digests`                    | 包含 `index.json` 的历史归档目录                 |
| `HORIZON_SOURCES` | `../data/sources.json`       | 公开订阅源配置文件路径                           |
| `HORIZON_CONFIG`  | `../data/config.github.json` | 简报策略配置文件路径（仅读取公开数量与等级字段） |

## 常用检查

```sh
npm run format
npx prettier --check .
HORIZON_SITE=https://horizon.example.com HORIZON_BASE=/ npm run build
npm run build
```

本地归档快照（`web/digests/`）、依赖（`web/node_modules/`）与构建产物（`web/dist/`）均已加入 `.gitignore`，不会随代码提交。

## 双站发布

Rito-492/Horizon 的 Pages 工作流使用同一份中文归档构建两个站点。GitHub Pages 沿用 `/Horizon/`。Vercel 使用 `https://horizon.rito-492.top/`，从 `vercel` 分支的 `public` 目录发布。该分支仅保留最新静态快照，请勿直接修改。两站共用导出的 API、类型定义和下载包。前端更新不需要重新生成简报。
