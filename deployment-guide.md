# deployment-guide.md｜Apache 与 Cloudflare Pages 部署指南

> 当前交付物已完成本地构建与静态验收；根据授权边界，未执行 Git 提交/推送或线上部署操作。

## 一、Apache 静态网站部署（本项目指定首选）

1. **上传构建产物**：将本地已构建的 `docs/.vitepress/dist/` 目录全部内容上传至服务器网站根目录（如 `/var/www/clashverget.homes/dist/`）。
2. **启用 Apache 模块**：确认服务器已开启 `mod_rewrite`、`mod_headers`、`mod_expires`、`mod_deflate` 与 SSL 模块。
3. **部署配置文件**：
   - 将 `deploy/apache/.htaccess` 复制到静态根目录（如果 VitePress 构建后清理目录，上传前可将 `.htaccess` 拷贝至 `dist/` 或在虚拟主机配置中直接写入规则）。
   - 参考 `deploy/apache/clashverget.homes.conf` 配置 `443` 端口 HTTPS 证书、`DocumentRoot`、`DirectoryIndex index.html` 与 `ErrorDocument 404 /404.html`。
4. **上线前索引状态确认**：
   - 若直接正式对外开放收录，使用默认 `npm run build` 产物（已含 `Allow: /`、`Sitemap: https://clashverget.homes/sitemap.xml` 与 `index, follow`）。
   - 若需先上测试域名内测锁定收录，构建时传入 `INDEXABLE=false npm run build` 并在服务器层配置基础访问保护。

## 二、Cloudflare Pages 备选零配置部署

1. **运行环境**：仓库已包含 `.node-version`（`22`）及 `package.json` `"engines": { "node": ">=20" }`，Cloudflare Pages 将自动匹配 Node 22。
2. **构建设置**：Build command 填 `npm run build`，Build output directory 填 `docs/.vitepress/dist`。
3. **响应头**：`docs/public/_headers` 已自动复制至 `dist/_headers`，包含安全响应头与静态资源缓存策略，且不包含 `X-Robots-Tag: noindex`。
4. **大体积媒体仓库推送**：如需将包含 24 张高清测速图的仓库推送至 GitHub，建议使用缓冲参数：
   `git -c http.postBuffer=524288000 -c http.version=HTTP/1.1 push -u origin main`
