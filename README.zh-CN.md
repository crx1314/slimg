# 瘦图 Slimg

[![Tests](https://github.com/crx1314/slimg/actions/workflows/test.yml/badge.svg)](https://github.com/crx1314/slimg/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-d8ff3e.svg)](LICENSE)
[![在线使用](https://img.shields.io/badge/%E2%96%B6_%E5%9C%A8%E7%BA%BF%E7%9B%B4%E6%8E%A5%E7%94%A8-Try_in_Browser-d8ff3e)](https://crx1314.github.io/slimg/)
[![Single file](https://img.shields.io/badge/%E5%8D%95%E6%96%87%E4%BB%B6-HTML-1b2118)]()
[![No upload](https://img.shields.io/badge/%E4%B8%8D%E4%B8%8A%E4%BC%A0-100%25_%E6%9C%AC%E5%9C%B0-1b2118)]()

**把图片压小，画质别糊弄。**

[**▶ 立即在线使用（不用安装、不上传）→**](https://crx1314.github.io/slimg/) · [下载单文件 HTML](https://github.com/crx1314/slimg/releases/latest) · [English](README.md)

<img src="assets/demo.gif" width="880" alt="瘦图 Slimg 演示：载入样片、压到 100 KB 以内、拖动滑杆对比前后画质">

瘦图 Slimg 是一个**单文件、零依赖、100% 离线**的批量图片压缩与格式转换工具。把 JPG / PNG / WebP / GIF / BMP / AVIF 拖进页面，选格式、拉画质、限最长边，或者直接说“每张不超过 200 KB”，它就在你的浏览器里当场压完：前后对比、单张下载、打包 ZIP 一步到位。

不上传、不登录、不排队、不限次数、没有水印。断网也能用，图片一张都不会离开你的电脑。

## 为什么不直接用 TinyPNG / iLoveIMG？

| | 瘦图 Slimg | 常见在线压图工具（TinyPNG / iLoveIMG） |
| --- | --- | --- |
| 价格 | 免费开源（MIT），没有付费档 | 免费额度有限，量大要订阅 |
| 图片去哪 | 只在你的浏览器内存里，永不上传 | 上传到厂商服务器处理 |
| 批量与每日限制 | 单次最多 80 张，没有每日次数限制 | 免费档通常有单次或每日上限 |
| 指定目标大小 | 内置“压到每张不超过 N KB”，自动搜画质和尺寸 | 通常要手调，或没有该功能 |
| 全部打包 ZIP | 内置 | 往往受限或要付费 |
| 断网可用 | 一个 HTML 文件，离线照用 | 必须联网 |

*第三方名称归其各自所有者；竞品功能与价格可能变化。如果你需要保留 EXIF/ICC、解码 HEIC 或接入云端流水线，请使用专业工具——Slimg 刻意只做“本地、轻量、压图”这一件事。*

## 适合人群

**适合：**

- 经常要压缩电商主图、公众号 / 小红书配图、PPT 插图、博客图片，又不想为批量压缩开会员的人；
- 被 TinyPNG、iLoveIMG 等在线工具的免费额度、上传队列、文件大小限制或等待时间卡住的人；
- 要投论文、交作业、传报名系统，被“必须小于 200 KB / 500 KB”卡住的人；
- 处理带人脸、证件、合同、医疗或客户素材的图片，不能上传到第三方服务器的人；
- 需要离线、内网、无外网环境，或只想把一个 HTML 文件发给同事直接用的人；
- 想要“压到指定 KB”而不是反复手动试画质的人。

**不适合：**

- 需要保留 EXIF / GPS / ICC 色彩配置、印刷级色彩管理或无损 PNG 极限压缩的专业后期；
- 需要处理 HEIC / HEIF 原生解码、SVG 矢量图、PSD / TIFF / RAW / 相机底片的人；
- 需要保留 GIF 动图所有帧、或批量视频 / PDF 压缩的人；
- 一次要处理几百上千张超大图、需要队列断点续传或云端转码的团队流水线；
- 想找 AI 修图、超分辨率、去背景、拼图排版工具的人——Slimg 只做“压缩与格式转换”这一件事。

## 它解决什么问题

- **在线压缩要上传**：不少工具把图片传到云端再排队处理，慢不说，隐私素材根本不敢传。Slimg 全程在浏览器内存里完成。
- **免费额度不够用**：一天几张、单次几张、超过就付费。Slimg 单次最多 80 张，没有每日次数限制，也不收费。
- **体积控制靠猜**：反复拖“画质 60 / 70 / 80”试不出来，干脆提供“每张不超过 N KB”的目标模式，自动二分画质并逐步缩放，达不到就如实告诉你。
- **下载要一张张点**：压完可以直接打包 ZIP，文件名自动加 `-slim` 后缀并处理重名冲突。
- **压得好不好看不见**：每张图都有前后体积、压掉比例和可拖动滑杆的对比灯箱，不用下到本地再放大看。

## 功能一览

| 模块 | 能做什么 |
| --- | --- |
| 导入 | 点击选择、整页拖拽、`Ctrl` / `⌘` + `V` 粘贴截图；一次最多 80 张；支持 JPG / PNG / WebP / GIF / BMP / AVIF；HEIC / HEIF / SVG、非图片、空文件、重复文件和超出上限的文件会被跳过并列出原因 |
| 样片 | 内置两张 Canvas 实时生成的中文样片，什么都不用准备就能试压 |
| 输出格式 | 智能（WebP）/ WebP / JPG / PNG；WebP 与 PNG 保留透明，JPG 透明区域自动补白底 |
| 画质 | Q20–100 滑杆，默认 82；照片建议 80–85，文字截图可拉到 90+ |
| 最长边 | 原尺寸 / 2560 / 1920 / 1280 / 800，只缩不放，等比缩放 |
| 目标大小 | 开启后按“每张不超过 N KB”（20–20480 KB，预设 100 / 200 / 500）自动搜索：先二分画质，不够再按比例缩尺寸；PNG 会自动切换到智能 WebP；实在压不到会标“未达目标”并显示实际体积 |
| 实时重压 | 改格式、画质、最长边或目标体积后自动重压，没有“开始”按钮 |
| 读数小票 | 实时统计已压张数、原图合计、压后合计、平均压掉比例、省下总体积 |
| 对比灯箱 | 每张图可打开原图 / 压后对比，拖动滑杆看细节，同时看到前后体积与输出参数 |
| 下载 | 单张下载（`原名-slim.webp/jpg/png`，重名自动 `-slim-2`）；一键打包 ZIP（纯 JS 生成，UTF-8 中文文件名、CRC32 校验） |
| 透明 | 顶部与底部展示离线说明；页面 CSP 禁止一切网络连接；不写 localStorage / IndexedDB，刷新即清空 |
| 响应式 | 桌面宽屏排布、手机单列；触屏可拖动对比滑杆 |

## 截图

前后对比灯箱：拖动滑杆看压前 / 压后细节，同时显示体积变化。

![前后对比灯箱](assets/screenshot-compare.png)

目标大小模式：两张样片都压到 100 KB 以内，输出参数与实际体积写在底片架上。

![目标大小 100 KB](assets/screenshot-target.png)

手机端：单列排布，无横向滚动，可触控对比。

<img src="assets/screenshot-mobile.png" width="300" alt="瘦图 Slimg 手机端">

## 快速开始

### 直接使用

1. 获取本仓库（下载 ZIP，或 `git clone`）。
2. 双击打开 `index.html`。不需要安装、构建、联网或启动服务器。
3. 没图也可以点「没图？拿两张样片试试」先看效果。

也可以使用任意静态服务器：

```bash
python3 -m http.server 8080
# 打开 http://localhost:8080
```

`index.html` 是完全自包含的：单独发给别人也能用，不依赖仓库里的任何其他文件。

### 在线使用

直接打开 <https://crx1314.github.io/slimg/> 即可，不用安装，也不会上传图片。页面加载完成后不再发起任何网络请求，断网后仍能继续压图。

### 下载单文件

到 [Releases](https://github.com/crx1314/slimg/releases/latest) 下载 `Slimg-v1.0.0.html`，双击打开就能用——就一个文件。

### 克隆到本地

```bash
git clone https://github.com/crx1314/slimg.git
cd slimg
# 直接双击 index.html 即可使用
```

## 使用指南

### 1. 放进图片

- 把一张或多张图片拖到页面任意位置；也可以点「选择图片 / 添加图片」或直接按 `Ctrl`（Mac 为 `⌘`）+ `V` 粘贴截图。
- 一次最多处理 80 张。超出上限、HEIC / HEIF、SVG、非图片、0 字节文件和已经在列表里的重复文件不会硬塞进去，而是在底片入口下方逐条写明原因。
- 图片只在当前页面内存里处理，刷新或关闭标签页后列表清空。

### 2. 调冲印参数

- **输出格式**：默认「智能」= WebP，通常体积最小且保留透明。要最大兼容性选 `JPG`（透明处补白底）；图标、线条图想要无损选 `PNG`。
- **画质**：Q20–100，默认 82。照片 80–85 通常已看不出差别；含小字的截图可以拉到 90+。
- **最长边**：只缩不放。比如选 1920，会把 4000×3000 等比缩成 1920×1440；比 1920 小的图保持原尺寸。
- **目标大小**：打开开关，填每张不超过多少 KB（20–20480，或点 100 / 200 / 500 预设）。程序会先尝试高画质；超了就二分搜索画质；还超就按比例缩小尺寸再搜，最多 9 轮。仍压不到目标时不会假装成功，会如实标「未达目标」并保留能做到的最小结果。

任何参数改动都会自动重压整批图片，不需要再找“开始”按钮。

### 3. 对比与下载

- 每张结果行显示输出格式、实际画质（目标模式下是自动搜出的 Q 值）、最长边与前后体积；点「对比」打开灯箱，拖动滑杆看原图与压后图。
- 「下载」保存单张，文件名形如 `原名-slim.webp`；重名自动加 `-slim-2`、`-slim-3`。
- 「打包下载 ZIP」把当前所有成功压缩的图片放进一个 ZIP。ZIP 不重复压缩图片（store-only），中文 / emoji 文件名使用 UTF-8 标记，Windows 资源管理器、macOS 归档工具和 7-Zip 均可正常打开。
- 「移除」删掉单张，「全部清空」清空当前列表；重新拖入同一张图会再次处理。

### 4. 文件命名与目标大小技巧

- 输出文件总是另存为新名字（带 `-slim`），不会覆盖原图。
- 追求“尽量小且清楚”：先选智能（WebP）+ Q80 左右；如果平台只认 JPG，就换 JPG。
- 追求“卡线过审”：打开目标大小，填系统要求的 KB 上限，例如 200；如果提示未达目标，先减少图片数量释内存，或确认目标没有小到不合理（例如把 4000px 照片压到 20 KB）。
- 证件照、图标等含透明区域：选 PNG 或 WebP，别选 JPG。

## 格式支持与已知限制

| 项目 | 说明 |
| --- | --- |
| 输入格式 | JPG / JPEG / PNG / WebP / GIF / BMP / AVIF（能否解码 AVIF 取决于浏览器） |
| 输出格式 | WebP（智能 / WebP）、JPG、PNG |
| 单次上限 | 80 张；没有每日次数限制。清空后可继续处理下一批 |
| 不支持 | HEIC / HEIF、SVG、TIFF、PSD、RAW、ICO、PDF；拖入会被跳过并提示原因 |
| GIF 动图 | 只取首帧，输出静态图片；不保留动画 |
| 元数据 | 重新编码为 Canvas 位图后，EXIF、GPS、ICC 等原图元数据不会保留；手机照片的旋转方向会被正确应用 |
| PNG | 无损编码，压完可能比原图还大；目标大小模式下 PNG 会自动改用智能（WebP） |
| 目标大小 | 极小目标（如把大照片压到几十 KB 以下）可能达不到，会标“未达目标”；PNG 不能直接压到指定体积 |
| 浏览器 | 建议使用较新的 Chrome / Edge / Firefox / Safari；需要浏览器支持 Canvas `toBlob` 和 WebP 编码，不支持 WebP 时会报错并建议换 JPG |
| 大文件 / 多图 | 处理在浏览器内存里进行，单张超大图或一次 80 张高像素照片会受设备内存与 CPU 限制，可能变慢 |
| ZIP | store-only（不额外压缩），单文件体积上限 4 GB 以内；已压缩过的图片再压也省不了多少，所以足够用 |
| 持久化 | 不保存任何图片到本地存储；刷新即清空，关闭前请先下载 |

## FAQ / 常见问题

**真的完全不上传吗？**

是的。页面 CSP 写了 `default-src 'none'` 和 `connect-src 'none'`，脚本连一条网络请求都发不出去。断网后双击 `index.html` 照样能用，所有解码、缩放、编码、ZIP 打包都在浏览器内存里完成。仓库里的端到端测试也会验证 `fetch` 被 CSP 拦截且页面没有任何外部请求。

**收费吗？有水印、次数限制或广告吗？**

不收费、无水印、无广告、无统计脚本、无账号，也没有每日次数限制。它是 MIT 协议的开源项目。

**为什么 PNG 压不下来，甚至比原图还大？**

PNG 是无损格式，Canvas 重新编码后不一定比原 PNG 更小；图标、线条图、纯色截图才适合 PNG。想明显变小请选「智能（WebP）」或 `JPG`。

**为什么目标大小显示“未达目标”？**

目标体积可能低于当前浏览器编码器能做到的下限（程序最多缩 9 轮，且不会把图缩到 32px 以下继续糊弄）。把目标调大一点、换 WebP / JPG，或减少图片尺寸再试。

**HEIC 照片为什么不行？**

桌面浏览器普遍不能把 HEIC 解码成位图。请先用手机 / 系统相册导出为 JPG 或 PNG，再拖进 Slimg。

**GIF 压完怎么不动了？**

Canvas 只能取 GIF 的第一帧，因此输出是静态图片。需要保留动画请使用专门的 GIF 压缩工具。

**会丢 EXIF / GPS 吗？**

会。重新画到 Canvas 再编码，输出文件不带原图 EXIF、GPS 和 ICC 配置。这对隐私通常是好事；如果你要保留这些元数据，请保留原图或使用专业工具。

**输出文件名为什么带 `-slim`？**

为了不覆盖原图，也方便你一眼区分压后文件。重名时会自动变成 `-slim-2`、`-slim-3`。

**一次能压多少张？手机上能用吗？**

当前列表一次最多 80 张，没有总次数限制。手机端可以打开使用，布局为单列并支持触控拖动对比，但大图批量处理受手机内存和浏览器编码能力限制。

**能商用吗？**

可以。代码采用 MIT 协议，可自由使用、修改、分发和商用；请保留 LICENSE 中的版权与许可声明。

## 隐私与安全

- 没有后端、账号体系、统计脚本、远程字体、CDN 或广告；
- 严格 CSP：`default-src 'none'`、`connect-src 'none'`、`media-src 'none'`、`form-action 'none'`；
- 图片只存在于浏览器内存，不写入 localStorage / IndexedDB / Service Worker，刷新页面即清空；
- 输出文件因重新编码不带 EXIF / GPS / ICC 等原图元数据；
- 页面不自动更新，也不会执行远程代码。

安全问题的报告方式见 [SECURITY.md](SECURITY.md)。

## 开发与测试

```bash
# 1. 核心引擎单元测试（无任何依赖，Node 18+）
node --test tests/core.test.mjs        # 或 npm test

# 2. 浏览器端到端测试（可选，需要 Playwright + Chromium）
pip install playwright
python -m playwright install chromium
python tests/e2e.py                   # 或 npm run test:e2e

# 3. 重新生成 README 截图、演示 GIF 和社交封面（需要 Pillow）
pip install pillow
python tests/make_growth_assets.py
```

Linux / CI 环境设置 `PLAYWRIGHT_USE_BUNDLED=1` 可直接使用 Playwright 自带的 Chromium；`.github/workflows/test.yml` 已按此配置 GitHub Actions。

### 目录结构

```text
slimg/
├── index.html              # 单文件应用（CSS + 核心引擎 + 交互全部内联）
├── assets/                 # README 截图、demo.gif 与社交封面
│   ├── demo.gif
│   ├── og-cover.png
│   ├── screenshot-desktop.png
│   ├── screenshot-compare.png
│   ├── screenshot-target.png
│   └── screenshot-mobile.png
├── tests/
│   ├── core.test.mjs       # 核心纯函数单元测试
│   ├── e2e.py              # Chromium 端到端回归
│   ├── screenshots.py      # 重新生成截图
│   └── make_growth_assets.py  # 重新生成 demo.gif + og-cover.png
├── robots.txt / sitemap.xml
├── .github/                # Actions 工作流、Issue / PR 模板
├── CONTRIBUTING.md
├── CHANGELOG.md
├── SECURITY.md
├── LICENSE
└── README.zh-CN.md
```

### 浏览器兼容性

面向支持 Canvas `toBlob`、`createImageBitmap`（或 `<img>` 回退）、Blob 下载与 ES2017+ 的现代浏览器：Chrome / Edge 90+、Firefox 90+、Safari 15+。WebP 输出需要浏览器支持 WebP 编码；不支持时页面会明确提示改选 JPG。AVIF 解码取决于浏览器版本。

## 参与贡献

欢迎提 Issue 和 PR，具体约定见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## Roadmap

以下只是可能的方向，不代表承诺：

- 可选的输出文件名模板与自定义后缀；
- 对 PNG 做更省体积的无损优化（如调色板量化）；
- 批量文件夹拖入与保留目录结构；
- 记住上次冲印参数（仅本地，不含图片）。

## 免责声明

本工具按“现状（AS IS）”提供，不附带任何明示或默示的担保，包括但不限于适销性、特定用途适用性和不侵权担保。

- 图片压缩与转码结果取决于浏览器内置编码器、设备性能与原始图片内容，可能出现画质下降、体积未达预期、颜色或透明通道变化等情况。**重要原图请务必自行保留，并在下载后逐张核验输出文件**是否符合你的使用要求。
- 重新编码会丢弃 EXIF / GPS / ICC 等元数据；依赖这些信息的归档、印刷、取证或合规场景请使用专业工具并咨询相关专业人士。
- 作者与贡献者不对因使用或无法使用本工具造成的任何直接、间接、附带或后果性损失（包括但不限于数据丢失、画质损失、业务损失、第三方索赔）承担责任。
- 使用者应自行确保对处理的图片拥有合法权利，并自行确认输出文件满足目标平台或机构的尺寸、格式与质量要求；不得利用本工具处理违法违规或侵权内容。

如果你同意以上内容，欢迎使用、Fork 并参与改进。

## 给个项目点个 Star

如果瘦图帮你省下了一次上传、一点额度或一笔订阅费，欢迎**点个 Star**，让更多人能搜到它；也可以把[在线地址](https://crx1314.github.io/slimg/)发给还在和在线压图工具较劲的朋友。

[![GitHub stars](https://img.shields.io/github/stars/crx1314/slimg?style=social)](https://github.com/crx1314/slimg)

## License

[MIT](LICENSE) © 2026 Slimg contributors