#!/usr/bin/env python3
"""把构建产物 + 内嵌资源拼成单个 HTML 文件。
用法: python3 scripts/make_single.py <上游工程目录> <esbuild输出目录> <目标HTML路径>
"""
import base64
import gzip
import os
import sys

WORK = sys.argv[1]
OUT = sys.argv[2]
DEST = sys.argv[3]


def gz_b64(path: str) -> str:
    raw = open(path, 'rb').read()
    return base64.b64encode(gzip.compress(raw, 9, mtime=0)).decode('ascii')


wasm_js = gz_b64(os.path.join(WORK, 'public/mediapipe/wasm/vision_wasm_module_internal.js'))
wasm_bin = gz_b64(os.path.join(WORK, 'public/mediapipe/wasm/vision_wasm_module_internal.wasm'))
model = gz_b64(os.path.join(WORK, 'public/models/hand_landmarker.task'))
worker = gz_b64(os.path.join(OUT, 'worker.js'))
main_js = open(os.path.join(OUT, 'main.js'), encoding='utf8').read()
main_css = open(os.path.join(OUT, 'main.css'), encoding='utf8').read()

# 内联脚本里若出现 </script> 会提前闭合，转义掉
main_js = main_js.replace('</script>', '<\\/script>')

html = f'''<!doctype html>
<html lang="zh-CN">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover, user-scalable=no" />
    <meta name="mobile-web-app-capable" content="yes" />
    <meta name="apple-mobile-web-app-capable" content="yes" />
    <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent" />
    <meta name="format-detection" content="telephone=no" />
    <meta name="theme-color" content="#02040f" />
    <meta name="description" content="极光粒子圣诞树：用真实双手手势控制的 3D 粒子交互作品（单文件离线版）" />
    <title>极光粒子圣诞树 · 用双手点亮圣诞</title>
    <link
      rel="icon"
      href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Cpath d='M32 4l7 14 12-4-7 16 10 14H10l10-14-7-16 12 4z' fill='%238fd3ff'/%3E%3Crect x='28' y='44' width='8' height='14' rx='2' fill='%23ffd27a'/%3E%3C/svg%3E"
    />
    <!--
      单文件版：基于 MIT 开源项目 tongzhoubao/particle-christmas-tree（极光粒子圣诞树）打包。
      把脚本、样式、字体、MediaPipe wasm 运行时、手部模型与识别 Worker 全部内嵌进这一个 HTML。
    -->
    <style>
      html {{ background: #02040f; }}
      #boot {{
        position: fixed; inset: 0; z-index: 2147483647; display: grid; place-content: center; justify-items: center;
        gap: 10px; padding: 24px; box-sizing: border-box; background: #02040f; color: #d7e6ff;
        font: 16px/1.8 'Microsoft YaHei UI', 'PingFang SC', 'Noto Sans SC', system-ui, sans-serif; text-align: center;
      }}
      #boot h1 {{ margin: 0; font-size: 18px; font-weight: 600; letter-spacing: 0.04em; }}
    </style>
    <style>{main_css}</style>
  </head>
  <body>
    <canvas id="scene" aria-label="极光粒子圣诞树三维场景"></canvas>
    <div id="ui-root"></div>
    <div id="boot">
      <h1 role="status">正在加载极光粒子圣诞树…</h1>
    </div>
    <noscript>需要启用 JavaScript 才能体验极光粒子圣诞树。</noscript>
    <script type="module">{main_js}</script>
    <script type="application/octet-stream" id="aurora-asset-wasm-js">{wasm_js}</script>
    <script type="application/octet-stream" id="aurora-asset-wasm-bin">{wasm_bin}</script>
    <script type="application/octet-stream" id="aurora-asset-model">{model}</script>
    <script type="application/octet-stream" id="aurora-asset-worker">{worker}</script>
  </body>
</html>
'''
with open(DEST, 'w', encoding='utf8') as f:
    f.write(html)
