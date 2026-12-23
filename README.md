# ROBOPlay · 极越 01 独立适配

> **项目已更名：ZkPlay 极越适配项目 → ROBOPlay。** 本仓库是更名后的新主页。
> ROBOPlay 仍基于用户提供的 `ZkPlay 0.4.6.apk` 二进制作独立适配；`ZkPlay`、`xcertplay`、`DiAuto` 作为上游/设计来源事实保留，不使用 DiPlay 的包名、签名、更新源或构建产物。

## 交付状态

- **已完成**：ROBOPlay 源码命名空间与可见品牌更名、新版本源码、独立签名 APK、新公开仓库与 Release、公开哈希清单、源码归档、主机测试、验证报告与实车清单。**`roboplay01.2 / 46003`** 根据首张实车更新中心照片修复 OEM 按钮浅色不可读与超宽屏布局。
- **实车证据边界**：已收到一张极越 01 实车照片，显示旧版更新中心打开，诊断读数为 `display-mode 6480x960`、请求 `(2160,0,6480,960)`；照片同时暴露旧版按钮被 OEM 配色成浅色条、文字几乎不可读及字号偏小，因此发起本修复。新配色/布局尚待第二轮实车照片确认。仍无 iPhone、emulator/Robolectric；不宣称“延迟明显优于 DiPlay”、窗口最终位置/遮挡通过、小宇宙实车被发现或车机内更新闭环已实车通过。
- **保留 Android 包名 `com.zkplay.zcar`**：这是原应用的安装身份，也是本适配器能在原 ZkPlay 工程坐标上持续签名的依据；更名不是更换上游包名，不是把其它项目套壳。
- **保留专用签名密钥/证书**：继续使用上一版 ZkPlay JiYue01 的独立 RSA 3072 密钥，让已安装 `0.4.6-jiyue01.1 / 46001` 可直接升级。证书主题 `CN=ZkPlay JiYue 01 Community Build` 是上一版遗留的技术身份，不改证书以保持 Android 签名连续；产品、源码命名空间、仓库、产物、界面新名称均为 ROBOPlay。

## 版本与产物

| 项目 | 值 |
|---|---|
| 产品名 | **ROBOPlay** |
| 包名 | `com.zkplay.zcar`（上游安装身份） |
| versionName | `0.4.6-roboplay01.2` |
| versionCode | `46003`（可由实车已装 `46002` 同签升级；更早 ZkPlay-JiYue01 为 46001；上游为 1307） |
| APK | [`ROBOPlay-JiYue01-0.4.6-roboplay01.2.apk`](dist/ROBOPlay-JiYue01-0.4.6-roboplay01.2.apk) |
| 大小 | 12,044,507 字节 |
| APK SHA-256 | `397159cf94899d00cf4e9c91df247c935be5ce6581e632e2e5c05d7184554f6a` |
| 签名 | APK v2 + v3；RSA 3072；证书 SHA-256 `2cbef0513787e64a91335b560b11656430dbfccc1b6358a3b52d5b3b4b08ba7d` |
| 包内架构 | `arm64-v8a`（极越 64 位座舱）与 `armeabi-v7a` |
| SDK | min 24 / target 37 / compile 37 |
| ROBOPlay GitHub | <https://github.com/mengkai0930-hub/ROBOPlay-JiYue01> |
| ROBOPlay Release | <https://github.com/mengkai0930-hub/ROBOPlay-JiYue01/releases/tag/v0.4.6-roboplay01.2> |
| 上一实车预览版（历史） | <https://github.com/mengkai0930-hub/ROBOPlay-JiYue01/releases/tag/v0.4.6-roboplay01.1>（46002；照片中的旧按钮样式） |
| 前一版仓库（仅历史/迁移镜像） | <https://github.com/mengkai0930-hub/ZkPlay-JiYue01>；旧版46001可从该仓库更新到同签46002 ROBOPlay，之后自动使用新仓库 |
| 公开回下载 | 匿名 HTTP200；四附件 `uploaded`、`matches=true`，APK/清单/源码哈希全部相等，详见 JSON |

最终 Release 的公开匿名回下载结果以本仓库 `verification/public-release-download.json`、GitHub Release digest 与最终交付回复为准；APK、`SHA256SUMS.txt`、`update-manifest.json`、源码归档均须匹配。

## 更名范围（实际改了什么）

1. **源码/工具命名空间**：适配 Java/Core 注入引用 `com.zkplay.jiyue` → `com.roboplay.jiyue`；SDK 线程/缓存、日志 tag、更新器 User-Agent、provider authority、下载缓存均改为 ROBOPlay。仅改本适配层命名空间；上游 `com.shilapi.xcertplay`、`com.zkplay.shell/zcar` 与签名模块入口不改，否则等于伪造另一个上游。
2. **可见品牌**：所有语言的 `app_name` 为 `ROBOPlay`；11 个语言资源文件与 2 个设置页 HTML 合计替换 2,150+ 处可见文案；core DEX 中 100 处安全的白名单品牌字面（不含协议头/标识符/存储键）改为 ROBOPlay，壳层仅更新显示/JSON提示而保留协议头。机械替换保留上游归属声明，并在中英文“关于”中明确写成“ROBOPlay 是基于 ZkPlay 的独立极越 01 适配”。
3. **兼容性保留**：不重命名上游 Java 类名/包名、SharedPreferences 键、`.zkbundle/.zkmod` 文件、`zkplay-base` 模块 ID 或后端协议头 `X-ZkPlay-*`。这些是上游通信/存储/签名的技术身份，不是对外产品名；保留它们避免官方扩展服务及升级数据被破坏。
4. **更新身份**：新更新器只认 `mengkai0930-hub/ROBOPlay-JiYue01`，校验资产 URL 前缀/结尾与仓库名；拒绝 DiPlay 旧仓库和旧 ZkPlay-JiYue01 作为 ROBOPlay 更新源。新的更新资产名统一 `ROBOPlay-JiYue01-…`。上一版 ZkPlay JiYue01 仅可作历史迁移镜像，不会成为 ROBOPlay 后续更新通道。

## 保留能力与实现

### 第 2、3 屏窗口

- `JiYueGeometry`：6480×960 全画布返回 `(2160,0,6480,960)`；4320 逻辑画布填满；2160/2032/2183 单窗留在当前画布内，安全回退。
- `JiYueRuntime.applyActivityWindow()` 在 `DiPlayActivity`/`CarPlayHostActivity` 的 `onCreate/onResume` 设应用自身 Window x/y/width/height；不强制全屏、不隐藏原车顶栏/Dock/系统栏、不改主驾 SR/车辆信号。API24–29 使用 `WindowManager.getDefaultDisplay().getMode()`，API30+ 优先 `getMaximumWindowMetrics()`。
- `OwnScreenStart.start()` 对投影宿主附加 `ActivityOptions.setLaunchBounds()`；OEM 拒绝时保留原异常回退。仅在生命周期状态变化时打 `ROBOPlayJiYue` 日志，无逐帧日志/二次缩放/转码。
- 未改原 `zkplay-video` / `zkplay-audio` 主链路、MediaCodec、Surface、AudioTrack 或焦点；因此没有给延迟增加新环节，但**尚无实车毫秒对比结果**。

### 小宇宙 Companion SDK 1.2.1（Adapter-only）

- 只用官方 `simo-companion-sdk-1.2.1.jar` 做 APK 注入编译，不导入 AAR/JAR 两份，不复制 AIDL/常量/Host 私有类。
- `com.roboplay.jiyue.SimoAdapterService` 是 DISCOVER 锚点；独立 worker 线程 `roboplay-jiyue-simo`、单例 `AdapterClient`、缓存 `roboplay_jiyue_simo_adapter_v1`；`PROTOCOL=1`、`CAPABILITIES=0`。
- 不声明 Playback/歌词/外观/透明度/诊断/生命周期/全屏/音频焦点。误收 lifecycle 返回 `DENIED/unsupported_command`。未实现的联动保持未实现，不虚报。

### 手动更新中心

- **`roboplay01.2` 实车照片回归修复**：`RoboPalette` 显式定义背景/文字/按钮配色，Activity 对 Button 先清除 OEM `backgroundTint`，再设置自绘圆角 `GradientDrawable`；检查=琥珀底深字、下载=青底深字、安装=绿底深字、返回=深灰蓝底浅字、禁用=深灰蓝底+描边+浅灰字。前景/背景对比度由主机断言验证：重要按钮≥7:1、禁用标签≥4.5:1、正文≥7:1。内容列上限约1320dp居中，标题40sp/正文22sp/状态24sp/按钮24sp，三操作并排等宽且可滚动。**新样式尚待实车照片复验。**
- 独立图标 **“ROBOPlay 极越01 更新”**（`com.roboplay.jiyue.JiYueUpdateActivity`），在同一 APK；普通打开只展示版本/检测信息，**不发网络请求**。
- 只有点击“检查更新”：未认证 GET `https://api.github.com/repos/mengkai0930-hub/ROBOPlay-JiYue01/releases/latest`，核实非 draft/prerelease，读 Release 的 `update-manifest.json`，包名须 `com.zkplay.zcar`、versionCode 必须更高、资产 URL 必须属于本 ROBOPlay 仓库。
- 只有点击“下载更新”：下载 APK 到 `cache/update/`，≤64 MiB；同时校验 `update-manifest.json` 与 `SHA256SUMS.txt` 同名条目，再实算 APK SHA-256；不符立即删除且不交系统安装器。
- 只有点击“安装”：用 PackageManager 预检 APK 可解析、包名相同、实际 versionCode 与清单一致且递增、签名证书摘要等于已安装版本；通过后由私有只读 provider 临时授权 `content://` 给 Android 系统安装器由用户确认，不静默安装/卸载。
- 不提供 GitHub 登录或 Token 输入。发布端只通过已授权 Connector 进程内存令牌操作，不落源码/APK/Release/日志。
- 原 ZkPlay 在线/后台更新已停用（`UpdateReleaseLookup.latest` 返回 null，`backgroundChecksEnabled` 恒 false，保存开关 no-op）；默认仅 ROBOPlay 更新中心手动动作。协议兼容头 `X-ZkPlay-*` 保留，不影响应用版本更新隔离。

## 仓库结构与复现

```text
adaptation/src/com/roboplay/jiyue/   ROBOPlay 适配层 Java 源码
tests/com/roboplay/jiyue/            主机纯逻辑断言
tooling/apply_smali_patches.py       对原始 core dex 的精确锚点补丁（ROBOPlay 注入）
tooling/rebuild_bundle.py            重打 core/bundle 并更新完整性哈希
tooling/rebrand_resources.py         可见资源更名（保留上游署名）
tooling/rebrand_smali_brand.py       仅 const-string 显示品牌更名，不改标识符/协议头
tooling/publish_release.py           仅发布到 ROBOPlay-JiYue01 并匿名回下载校验
docs/                                上游/延迟基线、实车验收、持续发版
verification/                        实际日志/报告/公开下载 JSON
dist/                                最终 APK、SHA256SUMS、更新清单、适配层源码归档
```

原始输入必须匹配 SHA-256 `9ae9f79e86cab9da87c4ef4f1d4181856f498d2a370c93015fe0014b2fbd0db4`；补丁锚点必须唯一命中否则失败。具体命令见[发布与后续更新](docs/发布与后续更新.md)。

## 验证摘要

- 主机纯逻辑：**36/36** 通过：原24项更名/几何/更新安全断言 + 12项 `RoboPalette` WCAG 对比度回归（含实车照片暴露的浅色按钮问题）。
- APK：`apktool 2.11.1` 重建退出0；javac/D8 退出0；`apksigner` v2/v3 通过；`aapt2` 显示 `com.zkplay.zcar`、`46003`、`0.4.6-roboplay01.2`、label `ROBOPlay`、两个 launcher；`apkanalyzer` 查 `com.roboplay.jiyue.*`、Simo DISCOVER、provider authority、协议/能力属性均存在。
- 二进制：classes3 使用新命名空间并含新仓库串；core dex 只引用新 helper；品牌字面更新但 `X-ZkPlay-*` 协议头保留；仅重建 core，可确认 audio/video/vehicle 未改。
- 发布：公开 Release 非 draft、非 prerelease；四个附件匿名下载 HTTP200 且哈希与本地/清单/GitHub digest 一致。实际结果见[验证报告](verification/适配验证报告.md)与最终公开 JSON。

## 许可证与上游边界

适配层源码按 GPL-3.0-or-later，见 `LICENSE-GPL-3.0.txt`。输入 APK“关于”原文说明其基于 xcertplay（GPL-3.0），界面遵循 DiAuto 设计（AGPL-3.0）；更名后保留并扩展署名。公开渠道未找到 ZkPlay 完整源码，ROBOPlay 仓库只提供适配层与可复现补丁；完整上游源码义务仍需向 ZkPlay 发布方取得，不能拿 shilapi/xcertplay 冒充。原文见[上游调查与延迟基线](docs/上游调查与延迟基线.md)。
