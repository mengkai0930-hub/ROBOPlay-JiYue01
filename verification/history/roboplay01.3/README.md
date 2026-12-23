# ROBOPlay · 极越 01 独立适配

> **项目沿革：** 最初名为 ZkPlay 极越适配项目，随后更名 **ROBOPlay**。本仓库是更名后的正式主页。
> ROBOPlay 基于用户提供的 `ZkPlay 0.4.6.apk` 二进制作独立适配；`ZkPlay`、`xcertplay`、`DiAuto` 作为上游/设计来源事实保留，不使用 DiPlay 的包名、签名、更新源或构建产物。

## 交付状态（2026-12-23，roboplay01.3 / 46004）

- **当前构建**：按操作者本次提供的 `D:\03-软件安装包\小宇宙适配包.zip` 中官方 **Simo Companion SDK 1.0.0** JAR 重新编译、D8、打包并签名，版本 `0.4.6-roboplay01.3 / 46004`。沿用上一版独立的 RSA3072 密钥与包名 `com.zkplay.zcar`，可由 `roboplay01.2 / 46003` 同签覆盖升级。
- **本次新增**：把 Adapter-only 注册同时接到正常 ROBOPlay 启动（`JiYueRuntime.applyActivityWindow`）与 Host 冷启动 `SimoAdapterService` 两个入口；SDK 构造/连接/缓存/Binder 全部改到进程级 worker。此前只依赖导出 Service 被 Host 创建，普通打开应用不会主动注册。**没有声称小宇宙已实车发现或注册成功。**
- **沿用能力**：原 ZkPlay 投影/解码/音频主链路与低延迟相关类保持原样；仅适配本应用顶层 Activity 窗口；含独立“ROBOPlay 极越01 更新”手动更新中心；ROBOPlay 01.2 已针对实车照片修复 OEM Button 浅色不可读和超宽屏布局，其新样式仍待实车复验。
- **证据边界**：本地无 Android 设备（`adb devices` 为空）；本轮只完成静态 APK/Manifest/DEX/签名/哈希审计与 JVM 主机断言。**46004 未实车运行、未与真实小宇宙 Host 联调、未测 iPhone/CarPlay 延迟**。不宣称“延迟明显优于 DiPlay”、2/3 屏最终位置/无遮挡/触控通过、新配色实车通过或车机内更新闭环实测成功。

## 版本与产物

| 项目 | 值 |
|---|---|
| 产品名 | **ROBOPlay** |
| 包名 | `com.zkplay.zcar`（上游安装身份不变） |
| versionName | `0.4.6-roboplay01.3` |
| versionCode | `46004`（可由 `46003`、`46002`… 同签升级；上游为 1307） |
| APK | [`ROBOPlay-JiYue01-0.4.6-roboplay01.3.apk`](dist/ROBOPlay-JiYue01-0.4.6-roboplay01.3.apk) |
| 大小 | 12,015,636 字节 |
| APK SHA-256 | `36e5cef64639b21c4f1307b0af80f4cafe9c2239a16606b297cf0fb13df57d6a` |
| 签名 | APK v2 + v3；RSA 3072；证书 SHA-256 `2cbef0513787e64a91335b560b11656430dbfccc1b6358a3b52d5b3b4b08ba7d` |
| 包内架构 | `arm64-v8a`、`armeabi-v7a` |
| SDK | min 24 / target 37 / compile 37 |
| 小宇宙 SDK | 官方 `simo-companion-sdk-1.0.0.jar`，SHA-256 `dd65f3d7b2f30f5d8be7040a2016c39d219380f8bd2270abf81db8d65a62c5a9`（与附件 `SHA256SUMS` 一致） |
| `classes3.dex` | 126,992 字节；SHA-256 `4e32320d3a7ca976c124da510a64dd8046e3978b74c5e5c15a3f974832687cf1` |
| 原 APK | 11,805,050 字节；SHA-256 `9ae9f79e86cab9da87c4ef4f1d4181856f498d2a370c93015fe0014b2fbd0db4` |
| 仓库 | <https://github.com/mengkai0930-hub/ROBOPlay-JiYue01> |
| 当前 Release | <https://github.com/mengkai0930-hub/ROBOPlay-JiYue01/releases/tag/v0.4.6-roboplay01.3> |
| 历史 Release | `v0.4.6-roboplay01.2`（46003，UI 回归修复）；`v0.4.6-roboplay01.1`（46002）；更早 `ZkPlay-JiYue01 v0.4.6-jiyue01.1`（46001，迁移镜像） |

最终公开回下载/匿名哈希结果见本仓库 [`verification/public-release-download.json`](verification/public-release-download.json)、GitHub Release digest 与 `SHA256SUMS.txt`。源码归档不把自身哈希写进包内，避免循环依赖。

## 小宇宙 Companion SDK 1.0.0（Adapter-only）

- 只用附件包内官方 JAR 参与编译、D8 注入；**未导入 AAR/JAR 两份**，未复制 AIDL/常量/Host 私有类，未把 1.2.1 的类混进本版。旧 01.2 的 1.2.1 制品仅留在历史 Release，不是当前构建输入。
- `com.roboplay.jiyue.SimoAdapterService`：导出 `adapter.DISCOVER` 锚点，`PROTOCOL=1`、`CAPABILITIES=0`；`onStartCommand` 返回 `START_STICKY`；正常打开 ROBOPlay 的顶层 Activity 也会经幂等 `ensureStarted()` 触发。
- 独立 `HandlerThread("roboplay-jiyue-simo")` + 串行 `Handler`；`AdapterClient` 构造、`connect()`、缓存读取、回调全在该 worker；单例，稳定缓存名 `roboplay_jiyue_simo_adapter_v1`。
- 能力位为 0：不消费/声明外观、明暗、透明度、背景、诊断、生命周期、全屏、歌词或播放。误收 lifecycle 返回 `DENIED/unsupported_command`。普通连接只绑定 Host，不申请会话、不出声、不抢焦点、不建第二个媒体会话。
- 最终 `classes3.dex` 定义 143 个类：25 个 ROBOPlay 适配/合成类 + 118 个小宇宙相关定义（含 D8 合成）；三 DEX 定义集合互不重叠，原始两 DEX 无 `kmp.buquee.simo.companion.*` 定义。清单仅 Adapter DISCOVER，未声明 playback DISCOVER 或媒体前台 Service。
- **未实现/未验证**：任何播放、队列、歌词、封面、语音目录、TTS、外观/主题联动均未实现，属预期边界；真实 Host 是否发现/注册实际未测。

## 第 2、3 屏窗口

- `JiYueGeometry`：6480×960 全画布返回 `(2160,0,6480,960)`；逻辑 4320 画布填满；2160/2032/2183 单窗/窄屏留在当前画布内，安全回退。
- `JiYueRuntime.applyActivityWindow()` 在 `DiPlayActivity`/`CarPlayHostActivity` 的 `onCreate/onResume` 设置应用自身 Window x/y/width/height；不强制全屏、不隐藏原车顶栏/Dock/系统栏、不改主驾 SR/车辆信号。
- `startOwnScreen()` 对投影宿主附加 `ActivityOptions.setLaunchBounds()`；OEM 拒绝回退普通启动。只在生命周期变化时记录日志，无逐帧日志、缩放、转码。
- 原有 `zkplay-video` / `zkplay-audio` 的 MediaCodec、Surface、AudioTrack、焦点/低延迟解码设置未改；`assets/bootstrap/zkplay-base.zkbundle` 只重建 core，audio/video/vehicle 原始字节保持。静态无新增环节不等于实测更低延迟。

## 手动更新中心（自 01.1 起，本版未改逻辑）

- 独立图标 **“ROBOPlay 极越01 更新”**（`com.roboplay.jiyue.JiYueUpdateActivity`）在同 APK 内；普通打开只读本机版本/诊断，不发网络请求。
- 点击“检查更新”才匿名 GET `https://api.github.com/repos/mengkai0930-hub/ROBOPlay-JiYue01/releases/latest`，核对非 draft/prerelease、读取 `update-manifest.json`、要求包名 `com.zkplay.zcar`、versionCode 更高、资产 URL 属于 ROBOPlay 仓库。
- 点击“下载更新”才下载到 `cache/update/`，≤64 MiB；交叉核对 manifest 与 `SHA256SUMS.txt` 同名条目并实算 APK SHA-256；不符立即删除不交安装器。
- 点击“安装更新”才用 PackageManager 预检可解析、同包名、实际 versionCode 与清单一致且递增、签名证书摘要等于已安装版本，然后通过私有只读 provider + 临时 `content://` 授权交 Android 系统安装器由用户确认；不静默安装/卸载。
- 不含 GitHub 登录或 Token 输入。发版只在电脑侧用已授权连接器，令牌不写源码/APK/Release/日志。
- 官方 ZkPlay 在线/后台更新入口已被停用（`UpdateReleaseLookup.latest` 返回 null、`backgroundChecksEnabled` 恒 false），仅此手动中心生效。原签官方 ZkPlay 与 ROBOPlay 签名不同，首次需自行备份后卸载重装；ROBOPlay 同签版本之间有升级链。
- 已知限制：更新中心依赖 GitHub API/下载可达；系统安装确认、同签覆盖与真实车机联网未在本环境实测。

## 仓库结构与复现

```text
adaptation/src/com/roboplay/jiyue/   ROBOPlay 适配层 Java 源码
tests/com/roboplay/jiyue/            主机 JVM 断言
tooling/build_release.py             全流程：javac → D8 → apktool → 加 classes3.dex → zipalign → apksigner
tooling/apply_smali_patches.py       原始 core dex 的锚点补丁（窗口/启动 bounds/停用旧更新）
tooling/rebuild_bundle.py            重打 core 模块并更新完整性哈希
tooling/rebrand_resources.py         可见资源更名（保留上游署名）
tooling/rebrand_smali_brand.py       仅安全显示品牌字面替换，不改标识符/协议头
tooling/publish_release.py           仅发布到 ROBOPlay-JiYue01 并匿名回下载校验
docs/                                上游/延迟基线、实车验收、持续发版
verification/                        实测日志/报告/历史/公开下载 JSON
dist/                                当前 APK、SHA256SUMS、更新清单、release notes、源码归档
```

复现命令示例（在解压的源码根运行；传入自己的 Android SDK/JDK/apktool 路径或使用脚本默认本机路径）：

```powershell
python tooling/build_release.py --original-apk "C:\path\to\ZkPlay 0.4.6.apk" --sdk-jar "C:\path\to\simo-companion-sdk-1.0.0.jar" --version 0.4.6-roboplay01.3
```

脚本校验原 APK 与 SDK jar 的 SHA-256、拒绝重复/意外 DEX 名、从不打印签名口令；输出 `build/v<version>/build-info.json`。签名密钥/密码只在本地 `signing/`，不在仓库、归档、APK 或日志。`signing/` 需离线安全备份；丢失则无法再同签覆盖。构建测试结果记录在 [`verification/适配验证报告.md`](verification/适配验证报告.md)。

## 许可证与上游边界

- 适配层源码按 GPL-3.0-or-later，见 `LICENSE-GPL-3.0.txt`。
- 输入 APK“关于”说明基于 xcertplay（GPL-3.0），界面遵循 DiAuto 设计（AGPL-3.0）；保留并扩展署名。公开渠道未定位到 ZkPlay 完整源码；仓库只提供适配层、补丁/构建工具与验证材料。完整上游对应源码义务仍需由 ZkPlay 发布方/权利人满足，不能拿 `shilapi/xcertplay` 或 DiPlay 冒充 ZkPlay 源码。
- 本地重建涉及对壳内 core 完整性入口的适配，只针对本适配构建；未绕过付费、DRM 或远程授权，详见上游调查与验证报告披露。
- 知识库《越狱小白鼠群》静态截点 2026-12-22 11:39 未收录 ZkPlay，本仓库不拿其它产品记录为其背书。
