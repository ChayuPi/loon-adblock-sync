# Loon 去广告插件同步

茶屿π 当前 Loon 启用的去广告类插件镜像，保留上游出处。内容归原作者所有，本仓库仅作个人备份/同步。

- `sources.json`：插件清单与上游 URL
- `plugins/`：同步下来的插件文件（文件头有出处注释）
- `scripts/sync.py`：同步脚本，`python3 scripts/sync.py`
- `.github/workflows/sync.yml`：每天自动同步并提交（需仓库 Actions 写权限）

在 Loon 里使用：把插件 URL 换成
`https://raw.githubusercontent.com/ChayuPi/loon-adblock-sync/main/plugins/<文件名>`

