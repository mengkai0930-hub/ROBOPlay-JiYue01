# ROBOPlay 极越 01 · roboplay01.2 车机 UI 修复验证报告

- 日期：2026-12-23（Asia/Shanghai）
- 项目：ROBOPlay（上游基线用户提供 `ZkPlay 0.4.6.apk`，SHA-256 `9ae9f79e86cab9da87c4ef4f1d4181856f498d2a370c93015fe0014b2fbd0db4`）
- 当前版本：`ROBOPlay-JiYue01-0.4.6-roboplay01.2.apk`，包名 `com.zkplay.zcar`，versionName `0.4.6-roboplay01.2`，versionCode `46003`；大小 12,044,507 字节
- APK SHA-256：`397159cf94899d00cf4e9c91df247c935be5ce6581e632e2e5c05d7184554f6a`
- 签名：沿用同把独立 RSA3072 密钥，v2+v3，证书 SHA-256 `2cbef0513787e64a91335b560b11656430dbfccc1b6358a3b52d5b3b4b08ba7d`。可由实车已装 `46002` 同签覆盖到 `46003`。

## 1. 首张极越 01 实车照片：证据与问题

用户提供一张车机照片（SHA-256 `ab66bcbae495b4493768bd6b3a56e3fb7fdfd7169f29df501bd0d8ef56897833`）。照片内容：

- 屏幕打开了 ROBOPlay 更新中心，显示旧版 `0.4.6-roboplay01.1`，versionCode `46002`。
- 安装界面诊断文字：`检测到的画布: 6480x960 (display-mode)`、`请求窗口: (2160,0,6480,960) 4320x960`、`模式: 极越01 第2、3屏 (x=2160..6480)`。这证明该次运行时 **更新 Activity 成功启动并取得了该诊断输入**；单张斜拍照片不能独立证明窗口的全局像素边界、触控区域、Dock/SR 无遮挡或附件位置全部合格，仍以实车验收为准。
- 可见问题：状态文字/正文能读但字号相对超宽画布偏小；四个系统 Material Button 被 OEM/显示环境的主题着色成近白/粉白浅条，按钮文字与浅底几乎同色，实际不可用。该问题是可见 UI 的**实车失败项**，不能把上一版写成“实车通过”。
- 照片未展示 CarPlay 已连接、音画延迟、小宇宙、更新下载或安装成功；这些仍未知。

## 2. 本轮实际改动（仅更新中心 UI）

- 新增纯 Java `RoboPalette`：所有背景、正文、状态和按钮颜色是显式 ARGB 常量，提供 WCAG 相对亮度/对比度函数，无 Android 依赖可主机测试。
- `JiYueUpdateActivity` 不再依赖 OEM Button tint：每个按钮先 `setBackgroundTintList(null)`，再 `setBackground(GradientDrawable)` 显式圆角/填充/描边；文本颜色也显式设置，`setEnabled/ setClickable / setFocusable` 与视觉状态同步。
- 启用配色：检查更新=琥珀底 `#FBBF24`+深字 `#201400`；下载更新=亮青底 `#38BDF8`+深字 `#041C2C`；安装更新=亮绿底 `#4ADE80`+深字 `#052E1A`；返回=深灰蓝底 `#334155`+浅字 `#F1F5F9`。禁用=深灰蓝底 `#1E293B`+描边 `#475569`+浅灰字 `#94A3B8`，保持可读，不再出现近白空条。
- 状态区用深蓝圆角卡片 `#0F2B44`、青色描边 `#227193`；默认/成功/警告/错误文本分别高对比明色。主要操作/正文/状态字体显式加粗。
- 超宽屏布局：ScrollView 内纵向内容列最大约1320dp、水平居中；车机4320宽不再拉长全宽；窄屏自适应收缩。标题40sp、正文/详情22sp、状态24sp粗体、按钮24sp粗体（最多两行）、footer19sp；dp/sp随密度缩放。三个更新操作并排等权，各至少70dp高，返回按钮300dp深色，整体保留纵向滚动防大字体/低高度截断。
- 没有改 core/签名模块、窗口桥、CarPlay 编解码、音频、小宇宙桥、SHA/包名/签名/versionCode 校验逻辑或更新源。

## 3. 已执行测试与构建

| 检查 | 结果 | 证据 |
|---|---|---|
| javac target8 + 官方 SDK jar | 退出0 | `verification/javac.log`；新增 `RoboPalette.class` |
| 主机断言 | **36/36** 通过 | `verification/unit-core-tests.log`；原24项更名/几何/更新安全 +12项配色回归 |
| D8 min-api24 | 退出0 | classes3.dex 160,112 B（旧156,596），SHA-256 `e7447bd61fc09564d0da6fb85af2baeadcf981cdd9903d58ea889ffc10a571c5` |
| apktool 重建 | 退出0 | `apktool.yml` 正确缩进 `46003 / 0.4.6-roboplay01.2`；资源重建含新字符串/颜色无关代码 |
| apksigner 验签 | v2/v3 true，1 signer | 证书 SHA-256 同上；与46002连续 |
| aapt/apkanalyzer | 通过 | `com.zkplay.zcar 46003 0.4.6-roboplay01.2`；label `ROBOPlay`；上游投影入口+`ROBOPlay 极越01 更新`两个 launcher；原 Simo/provider/权限保持 |
| APK 归档 | 通过 | 220 entries/testzip无坏项；新 APK hash/大小见上；原始核心 bundle SHA `f9036f…` 未改 |

实际 WCAG 对比度（`RoboPalette.contrast` 主机实算；阈值是工程检查，不是医疗/法规认证或相机测量）：

| 前景/背景用途 | 对比度 |
|---|---:|
| 正文 TEXT / BG | 18.77:1 |
| 辅助说明 MUTED / BG | 11.30:1 |
| 检查按钮 CHECK | 10.83:1 |
| 下载按钮 DOWNLOAD | 8.12:1 |
| 安装按钮 INSTALL | 8.53:1 |
| 中性返回按钮 | 9.45:1 |
| 禁用按钮文本 | 5.71:1 |
| ACCENT 状态/STATUS_BG | 10.00:1 |
| OK 状态/STATUS_BG | 10.32:1 |
| WARN 状态/STATUS_BG | 11.63:1 |
| ERR 状态/STATUS_BG | 7.63:1 |

## 4. 发布与匿名回下载

发布到唯一正式更新源 <https://github.com/mengkai0930-hub/ROBOPlay-JiYue01>，新 Release tag `v0.4.6-roboplay01.2`；上一版 `v0.4.6-roboplay01.1` 保留历史，不覆盖。新 Release 四附件为 `ROBOPlay-JiYue01-0.4.6-roboplay01.2.apk`、`SHA256SUMS.txt`、`update-manifest.json`、`ROBOPlay-JiYue01-0.4.6-roboplay01.2-adapter-source.zip`。

发布脚本先上传四附件再取消草稿，并以无 Authorization 的独立 GET 回下载。实测 `public-release-download.json`：`ok=true`、`draft=false`、`prerelease=false`、`authenticated_download=false`、四附件 HTTP200/`uploaded`/`matches=true`，匿名实算与本地及 GitHub digest 全一致：

| 公开附件 | 字节数 | SHA-256 |
|---|---:|---|
| `ROBOPlay-JiYue01-0.4.6-roboplay01.2.apk` | 12,044,507 | `397159cf94899d00cf4e9c91df247c935be5ce6581e632e2e5c05d7184554f6a` |
| `SHA256SUMS.txt` | 314 | `c88a1561465466f9466add38889af0098b8033689c22e2c2a946b74f39320d50` |
| `update-manifest.json` | 669 | `4f9fc79531295edc6e703b8def7c2e740460c4ff9fde7bc0280b716137137dcb` |
| `ROBOPlay-JiYue01-0.4.6-roboplay01.2-adapter-source.zip` | 10,971,316 | `96407512a8145624e47402283880e7340e9bab0e8139c9dbe0cb648166d66aa2` |

更新清单经公开下载核对字段：`schemaVersion=1`、`product=ROBOPlay`、`packageName=com.zkplay.zcar`、`versionName=0.4.6-roboplay01.2`、`versionCode=46003`、`apkSize=12044507`、`apkSha256=397159cf…554f6a`、`sourceRepository=mengkai0930-hub/ROBOPlay-JiYue01`、`channel=stable`。README/源码归档/Release 不含私钥、密码、Token 或 `.idsig`。

## 5. 仍未验证/不能宣称

- **新配色/居中布局尚未实车复拍**：没有 Android 设备/emulator可渲染真机 OEM 主题。主机断言证明颜色数值高对比、代码显式绕开 tint、DEX/APK 已更新；仍需实车点开 `roboplay01.2` 拍第二张照片确认三按钮/禁用态/滚动全部清晰。若车机仍显示旧白色条，应先确认版本已到 `46003` 并收集新截图/log。
- **原照片仅证明旧版更新界面在该次实车运行可见与诊断读数**；不证明最终2/3屏位置、无遮挡、触控、Dock/SR安全验收。
- **未测 CarPlay 连接稳定性/延迟/与 DiPlay 对比**，无 iPhone；不声称“明显更优”。
- **小宇宙实车发现未测**；Adapter-only声明和能力未变。
- **未实车点按新下载→校验→系统安装覆盖至46003**；公开 Release 下载/哈希验证不等同车机内流程实测。无 emulator/Robolectric/上游完整测试套。
- **上游完整 ZkPlay 源码未找到**；本归档是 ROBOPlay 适配源码/补丁/测试，保留原GPL/AGPL署名义务。
