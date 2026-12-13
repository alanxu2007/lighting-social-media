# Lighting Social Media · 灯具外贸社媒助手

[下载安装包 / Download the skill](lighting-social-media.zip?raw=true) · [MIT License](LICENSE)

A Codex skill for lighting exporters. Prepare multilingual marketing drafts, select products without repeating URLs for 30 days, and plan vertical ads using real product imagery. No automatic posting. Rendering depends on tools available in the host.

Download lighting-social-media.zip and extract the lighting-social-media folder into ~/.codex/skills/. Start a new session and invoke $lighting-social-media with a product photo. Python 3.9+ is required for product selection only.

请下载上方安装包，解压后按下方步骤安装。仓库首页平铺展示源码，安装包内已按 Codex 标准目录整理。示例目录只用于演示，请替换为自己的产品。


面向灯具外贸的 Codex Skill。根据真实产品资料准备 Facebook、Instagram、LinkedIn、TikTok 和 Pinterest 多语种草稿，使用真实产品图策划 20 秒生活方式广告。默认人工审核，不自动发布。

## 快速开始

1. 解压后将含 SKILL.md 的 lighting-social-media 文件夹复制到个人技能目录，例如 ~/.codex/skills/。新开会话。
2. 上传有权使用的实物图，输入「$lighting-social-media 为这款壁灯写英国酒店采购推广文案，只要草稿」。在消息中提供品牌和官网。
3. 每日选品需要 Python 3.9+。将 references/catalog.csv 示例换成真实产品，保留表头。也可指定 HTTPS 产品专用 XML urlset，仅支持同域链接，不支持 sitemap 索引。
4. 在本目录运行 python scripts/daily.py --offline 预览。可用 --sitemap 加上站点地图网址代替 --offline。读取失败会回退 CSV。完成审核后用相同参数追加 --save "预览返回的网址" 登记。同日复用，满 30 天可再次入选。历史保存在 ~/.lighting-social-media/social.sqlite。不同品牌请分别指定 --db。

## 范围

Python 脚本仅负责选品与登记。文案、素材处理和视频制作依赖宿主模型及可用工具，视频需另备 FFmpeg 和素材。本包不含独立视频渲染器、产品图库、账号或定时服务。不要提交自用目录、数据库或未授权素材。
