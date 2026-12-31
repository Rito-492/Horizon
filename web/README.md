# Horizon 本地前端

使用 Node.js >=22.23.4 和 npm。从仓库根目录执行以下命令，用本地 Git 远端跟踪分支中的归档预览。若缺少该分支，先执行 `git fetch origin digest-history:refs/remotes/origin/digest-history`。

```sh
git archive origin/digest-history digests | tar -x -C web
cd web
npm ci
npm run dev
```

访问 http://localhost:4321/Horizon/ 。生产构建使用 `npm run build`，再执行 `npm run preview`。可用环境变量 HORIZON_DIGESTS 指向其他包含 index.json 的归档目录。快照不随代码提交，更新后重新构建。

页面源自 Rito-492/Rito-492.github.io，保留原许可。导航中的博客栏目指向原站。此目录独立于当前 Jekyll 发布流程。
