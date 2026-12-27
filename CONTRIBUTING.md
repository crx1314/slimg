# 参与贡献

感谢愿意改进瘦图 Slimg。提交 Issue 或 Pull Request 前，请先看下面的约定。

## 本地验证

```bash
# 1. 核心单元测试（无依赖，Node 18+）
npm test

# 2. 可选：浏览器端到端测试
pip install playwright
python -m playwright install chromium
npm run test:e2e   # 等价于 python3 tests/e2e.py

# 3. 可选：重新生成 README 截图
npm run screenshots
```

提交前也可以先看一下 `.github/ISSUE_TEMPLATE/` 和 `.github/PULL_REQUEST_TEMPLATE.md` 里的约定。

## 必须遵守的设计约束

1. **单文件交付**：`index.html` 必须继续作为独立、可直接打开的单文件应用存在。CSS 与 JavaScript 保持内联，不引入构建步骤、运行时依赖或外部 CDN 资源。
2. **离线与隐私**：不添加任何网络请求、远程字体、远程图片、统计脚本、广告或上传逻辑；不要放宽 `<meta http-equiv="Content-Security-Policy">`。图片数据不落盘、不进持久化缓存。
3. **核心逻辑纯函数化**：格式映射、尺寸缩放规划、文件分类、文件名生成、CRC32 / ZIP 打包等放在 `<script id="core-js">` 中，通过 `globalThis.SlimgCore` 暴露，不访问 DOM；每个行为变化都在 `tests/core.test.mjs` 中补充用例。
4. **不虚报结果**：目标大小达不到就如实显示“未达目标”和实际体积；不静默丢弃文件，不支持的格式、重复项、超出 80 张上限都要在页面上列出原因。
5. **文案与界面**：界面使用简体中文；保持暗房 / 冲印读数小票的视觉风格与现有颜色变量，不引入“AI 渐变”或千篇一律的圆角卡片。
6. **错误可理解**：解码失败、浏览器不支持 WebP、导出为空等报错要用人话说明原因和下一步怎么做，不直接抛出堆栈。

## 提交 Pull Request

- 从 `main` 拉分支，保持一次 PR 只做一件事。
- 说明动机、用户可见的变化和验证方式；界面改动请附上桌面与移动端截图。
- 确认 `npm test` 和 `python3 tests/e2e.py` 均通过（后者如果本地装了 Playwright）。
- 新增功能请在 README 的功能表 / 使用指南中同步说明；已知限制也请如实写入。

## 报告问题

提 Issue 时请尽量附上：

- 浏览器与操作系统版本；
- 图片的格式、尺寸、体积，以及使用的输出格式 / 画质 / 最长边 / 目标大小设置；
- 你期望的输出与实际结果（如涉及隐私，请用不包含个人信息的图片复现）；
- 控制台是否有报错（F12 → Console）。