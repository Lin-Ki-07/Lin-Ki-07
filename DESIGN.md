# 主页维护说明

- README.md：GitHub 个人主页内容；项目名称和链接可以直接编辑。
- assets/header.gif：黑白像素机器人横幅，包含眨眼和光标闪烁。
- assets/header.png：同一横幅的静态版本；不需要动画时替换 README 图片路径即可。
- assets/robot-avatar.png：512 × 512 头像备选，可在 GitHub Settings → Public profile 上传。
- scripts/build_profile.py：素材及初始文案生成脚本，需要 Python 和 Pillow；重新运行会覆盖 README.md，请先保存手工修改。

横幅使用本仓库素材，无第三方图片 API、访问计数器或定时任务。正文沿用 GitHub 默认主题，兼容深色与浅色模式。原生置顶仓库和账号头像需在 GitHub 页面中单独设置；本仓库不会自动修改它们。
