# ROBOPlay 极越01 0.4.6-roboplay01.3

本版按操作者本次提供的官方适配包 `小宇宙适配包.zip` 重新接线并构建。项目仍为 **ROBOPlay**，Android 包名仍 `com.zkplay.zcar`，继续使用同一把独立 RSA3072 密钥；versionCode `46004` 可由已装 `0.4.6-roboplay01.2 / 46003` 同签覆盖升级。仍基于操作者提供的 `ZkPlay 0.4.6.apk`，不是另一个上游，也不使用 DiPlay 的包名、签名或更新源。

## 本次实际改动

- **小宇宙 SDK 制品改为本次附件中的官方 1.0.0**：`小宇宙适配包.zip` 的 SHA-256 为 `12bf6c866842585e9068f1f83d1c49785ef5a093a9bb01f9b9a53e91feda46f0`；包内 `SHA256SUMS` 两个条目均与本机实算一致。最终 APK 的 `classes3.dex` 只由 ROBOPlay 适配层 class 与包内唯一 `simo-companion-sdk-1.0.0.jar`（SHA-256 `dd65f3d7b2f30f5d8be7040a2016c39d219380f8bd2270abf81db8d65a62c5a9`）经 D8 生成；没有同时塞入 AAR，没有复制 AIDL/协议常量，也没有带入 1.2.1 才有的 `FullscreenController`、`TimedTextTrack` 等类。旧版 01.2 使用的 1.2.1 JAR 不再包含在本版产物中。
- **把 Adapter 注册接到两个真实入口**：`SimoAdapterService` 仍是唯一的进程级客户端与导出的 `adapter.DISCOVER` 锚点；Host 冷拉起 Service 或用户正常打开 ROBOPlay 的顶层 Activity 时，都会调用幂等 `ensureStarted()`。此前仅依赖 Service 被创建，普通打开 Activity 不会主动注册。现在 `JiYueRuntime.applyActivityWindow()` 在生命周期转换时启动同一 worker，首次之后仅做一次静态判断，不接触解码、渲染、Surface、音频或逐帧路径。
- **按 SDK 线程合同构造**：`HandlerThread`/串行 `Handler`、`AdapterClient` 构造、`connect()`、缓存读取和 Binder 事务都在 `roboplay-jiyue-simo` 后台 worker；主线程不读缓存、不发起 Binder。显式 `onStartCommand` 返回 `START_STICKY`，仅用于让 Host 能冷启动发现锚点。
- **能力仍然如实为 0**：`PROTOCOL=1`、`CAPABILITIES=0`。只注册 Adapter 基础通道，不声明外观、明暗、透明度、诊断、生命周期、全屏、歌词、媒体播放或音频焦点；误收 lifecycle 回 `DENIED/unsupported_command`。SDK 的普通 `connect()` 不申请播放、不替换 ROBOPlay 原有视频/音频链路、不新增媒体会话或焦点竞争。小宇宙的播放/歌词/语音等联动在本版**未实现**，不虚报。
- **主链路/更新/界面逻辑保持**：没有改 `zkplay-audio`、`zkplay-video`、`zkplay-vehicle` 原始模块字节，没有新增转解码、缩放、拷贝或逐帧日志；未改更新器的 SHA-256、同包名、同签名、versionCode 递增校验和手动触发约束；未改 01.2 的显式高对比配色与超宽屏布局。

## 构建与主机校验

- 输入原 APK：11,805,050 字节，SHA-256 `9ae9f79e86cab9da87c4ef4f1d4181856f498d2a370c93015fe0014b2fbd0db4`，未改写桌面原文件。
- `javac`（target 8，classpath 仅 Android 平台 stub + 这一个 SDK jar）退出 0；`d8 --release --min-api 24` 退出 0。`classes3.dex` 为 **126,992 字节**，SHA-256 `4e32320d3a7ca976c124da510a64dd8046e3978b74c5e5c15a3f974832687cf1`；DEX 类定义审计为 25 个适配/合成类 + 118 个小宇宙相关定义（含 D8 合成），与旧 DEX 定义零重叠，`classes.dex`/`classes2.dex` 中无 SDK/Companion 定义。
- `apktool 2.11.1` 重建退出 0；`zipalign -p 4` 成功；`apksigner` 验签 v2=true、v3=true、1 signer；证书 SHA-256 `2cbef0513787e64a91335b560b11656430dbfccc1b6358a3b52d5b3b4b08ba7d`。`aapt2` 实测 `com.zkplay.zcar`、versionCode `46004`、versionName `0.4.6-roboplay01.3`、application-label `ROBOPlay`、架构 `arm64-v8a` + `armeabi-v7a`。
- 二进制 Manifest 中可见导出的 `com.roboplay.jiyue.SimoAdapterService`、`adapter.DISCOVER`、`adapter.PROTOCOL=1`、`adapter.CAPABILITIES=0`、对 Host 包 `com.jidu.media.universe` 的可见性、`kmp.buquee.simo.permission.COMPANION` 兼容声明，以及 ROBOPlay 更新中心 Activity/私有只读 provider；没有声明 playback DISCOVER 或媒体前台 Service。
- 主机纯逻辑断言 **36/36** 通过：24 项几何/更新安全/身份 + 12 项配色对比度回归。它们是 JVM 断言，不是 Android/Xposed/Robolectric 运行结果。
- 本版 APK：**12,015,636 字节**，SHA-256 `36e5cef64639b21c4f1307b0af80f4cafe9c2239a16606b297cf0fb13df57d6a`。完整实测日志与限制见仓库 `verification/`。

## 仍未实机验证（不作通过声明）

- 当前环境 `adb devices` 为空，无 Android 车机或 emulator。**本轮未在极越 01 实车、小宇宙 Host 或 iPhone 上运行过 46004**；不能声称 Host 已发现 ROBOPlay、Binder 已注册、窗口最终位置/无遮挡/触控通过、新 UI 配色已由实车照片确认、CarPlay 延迟明显优于 DiPlay，或车机内下载→校验→系统安装覆盖已实测。此前实车照片只与更早的 `roboplay01.1 / 46002` 有关，且暴露的 UI 问题催生了 01.2 修复，不能拿来替本版背书。
- DEX/Manifest/签名/哈希与 JVM 断言是本地静态与主机层证据。要确认小宇宙联动，请在车机同时安装小宇宙与 ROBOPlay 后查看协作者/日志是否出现 Adapter-only 注册，并再验证实车窗口与延迟。
- 更新清单只指向 `mengkai0930-hub/ROBOPlay-JiYue01` 的公开 Release；公开回下载哈希以该仓库 `verification/public-release-download.json` 为准，不等同车机上实际点按成功。
- 公开渠道未定位到 ZkPlay 完整源码；本归档只包含 ROBOPlay 独立适配层、重建脚本/补丁、测试与文档，上游 GPL/AGPL 署名与义务保留。
