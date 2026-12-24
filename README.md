# 极光粒子圣诞树 · 单文件网页版（手机/微信可打开）

基于 MIT 开源项目 [tongzhoubao/particle-christmas-tree](https://github.com/tongzhoubao/particle-christmas-tree) 改造：
把脚本、样式、字体、MediaPipe wasm 运行时、手部模型与识别 Worker 全部内嵌进一个 HTML，
并做了手机竖屏/横屏适配与微信内置浏览器兼容加固（ES2017、解压回退、微信 UA 摄像头提示）。

- 手机/电脑访问：https://luck-8888.github.io/xmas-tree/
- jsDelivr 镜像：https://cdn.jsdelivr.net/gh/LUCK-8888/xmas-tree@site/index.html

本仓库只存放补丁（`overlay/modifications.patch`）、组装脚本（`scripts/make_single.py`）和 GitHub Actions 工作流；
`main` 分支推送后由 Actions 拉取上游源码、应用补丁、用 esbuild 打包并拼成单文件，自动部署到 GitHub Pages 并镜像到 `site` 分支。
