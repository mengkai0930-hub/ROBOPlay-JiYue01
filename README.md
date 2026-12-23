# ROBOPlay · 极越 01 独立适配

> 最初名为 ZkPlay 极越适配项目，随后更名 **ROBOPlay**。本仓库基于操作者提供的 `ZkPlay 0.4.6.apk` 二进制作独立适配，不使用 DiPlay 的包名、签名、更新源或构建产物。

## 当前状态：roboplay01.5 / 46006（实车错位与点击无响应修复）

**实车失败反馈**：操作者发来 46005 实车照片（SHA-256 `b4319ac3…58d7f`）——更新中心变成错位窄列、文字/按钮很小或被裁，点击无反应。已确认这是上一版强制窗口几何的失败，不是车机网络问题。**46006 为修复版，尚未在实车确认解决。**

本轮具体改动：

1. **撤回强制改 Window 参数**：`JiYueRuntime.applyActivityWindow()` 不再写 `lp.x/y/width/height/gravity`、不调用 `setAttributes`、不碰Window flags；保留方法名仅供 core 生命周期 Hook 调用，实际只做幂等小宇宙 Adapter 初始化和真实窗口读数日志。
2. **撤回 `setLaunchBounds`**：`OwnScreenStart` Hook 调用的 `startOwnScreen()` 恢复普通 `startActivity`，不再把 `(2160,0,6480,960)` 强塞给 OEM 任务管理器。
3. **更新中心真正按实际窗口排版**：新增纯 Java `ResponsiveLayout`；`JiYueUpdateActivity` 内 ScrollView 子列 `MATCH_PARENT`，用 ScrollView 实测宽度动态计算对称外边距，不再用 `DisplayMetrics.widthPixels` 算固定宽列。标题、状态卡、三按钮都在实际可达宽度内，绘制与点击来自同一View树。
4. **诊断只报真实观测**：改为 `getCurrentWindowMetrics` + DecorView测量宽高 + `getWindowVisibleDisplayFrame`，首帧后刷新；不再把请求值写成“检测到的窗口”。
5. **取舍**：不再强求占第2、3屏，系统给什么窗口就在其中完整显示。原请求方案在实车已失败；后续如需双屏应由经验证的OEM窗口容器提供真实 bounds，不在Activity里硬写坐标。

**证据边界**：本机 `adb devices` 为空，无Android/极越实车/iPhone。46006只完成构建、字节码/签名/资源/DEX审计及 JVM 主机断言；不能宣称实车已通过。上一版更新按钮不响应，本次请用应用管家/ADB/文件管理直接同签覆盖安装46006（不用卸载、不清数据），再按 `docs/实车验收清单.md` 复验并保留新诊断行/照片/log。46005失败照片与旧版“实车已打开”证据均保留在 `verification/history` 和本报告。

## 版本与产物

| 项目 | 值 |
|---|---|
| 产品名 | **ROBOPlay** |
| 包名 | `com.zkplay.zcar`（上游安装身份不变） |
| versionName | `0.4.6-roboplay01.5` |
| versionCode | `46006`（可由 `46005` 等同签覆盖；上游为1307） |
| APK | [`ROBOPlay-JiYue01-0.4.6-roboplay01.5.apk`](dist/ROBOPlay-JiYue01-0.4.6-roboplay01.5.apk) |
| 大小 | 11,720,641 字节 |
| APK SHA-256 | `5717f94cac79862b20206f3f391da882a5de6ae8047b11dc4ea8b65dd4c83ef4` |
| 签名 | APK v2+v3；RSA3072；证书 SHA-256 `2cbef0513787e64a91335b560b11656430dbfccc1b6358a3b52d5b3b4b08ba7d` |
| 包内架构 | `arm64-v8a`、`armeabi-v7a`；min24/target37/compile37 |
| 小宇宙 SDK | 官方 `simo-companion-sdk-1.0.0.jar`，SHA-256 `dd65f3d7b2f30f5d8be7040a2016c39d219380f8bd2270abf81db8d65a62c5a9`，Adapter-only 不变 |
| `classes3.dex` | 128,488 B；SHA-256 `43bd2c1bca95b3622e1473c0dc8e052dbcd73305d05d010ecdba0c2c5d873f84`；146定义类=28适配/合成+118 SDK相关 |
| core/品牌基线 | 沿用01.4：core DEX 4,490,372 B `c6d26ed3…c92c28`；bundle 2,094,214 B `e70f2a28…ff887`；原 `classes.dex`/`classes2.dex`/audio/video/vehicle字节不变 |
| 原 APK | 11,805,050 B；SHA-256 `9ae9f79e86cab9da87c4ef4f1d4181856f498d2a370c93015fe0014b2fbd0db4` |
| 仓库 | <https://github.com/mengkai0930-hub/ROBOPlay-JiYue01> |
| 当前 Release | <https://github.com/mengkai0930-hub/ROBOPlay-JiYue01/releases/tag/v0.4.6-roboplay01.5> |
| 历史 | `roboplay01.4/46005`（极氪→极越品牌，实车错位点不动）；`01.3/46004`（小宇宙SDK1.0.0）；`01.2/46003`（配色布局尝试，仍未解决窗口问题）；`01.1/46002`；`jiyue01.1/46001`迁移前身 |

公开回下载结果以 [`verification/public-release-download.json`](verification/public-release-download.json) 为准；电脑下载校验≠车机实机通过。归档不含签名私钥/密码/Token，也不写自身哈希。

## 本轮修改文件与原因

- `adaptation/src/com/roboplay/jiyue/JiYueRuntime.java`：删除 `WindowManager.LayoutParams`/`ActivityOptions` 相关强改；`applyActivityWindow` 名称保留但只做Simo初始化与真实窗口只读诊断；`startOwnScreen`恢复标准启动；`diagnosticSummary`显示真实 metrics。
- `adaptation/src/com/roboplay/jiyue/JiYueUpdateActivity.java`：移除固定 `contentWidth` 与 `FrameLayout` 居中；根列 `MATCH_PARENT`，ScrollView `onLayoutChange` 以实际宽度调用 `ResponsiveLayout.outerPadding` 调padding；首帧后刷新真实诊断。保留显式按钮/字体配色、手动更新逻辑。
- `adaptation/src/com/roboplay/jiyue/ResponsiveLayout.java`：新增纯Java列宽/边距算术，窄窗不裁、宽窗限宽居中、奇数/极小窗边界可测。
- `tests/com/roboplay/jiyue/AdaptationCoreSelfTest.java`：新增11项断言，总47/47。
- `apktool.yml`：`46006 / 0.4.6-roboplay01.5`。core smali未改，因此没有重汇编 core，直接沿用01.4 bundle；小宇宙SDK/音频/视频/车辆模块位不碰。

编译后 `javap -c -p` 实测：适配类中 `WindowManager.LayoutParams.setAttributes`写入0处、`setLaunchBounds`/`ActivityOptions`0处、旧 `getDisplayMetrics().widthPixels`布局路径0处；只有只读 `getCurrentWindowMetrics`/`getWindowVisibleDisplayFrame`，唯一`Intent.addFlags`是安装器Intent，与窗口无关。详见 [`verification/适配验证报告.md`](verification/适配验证报告.md)。

## 保留的历史适配

### 极氪→极越可见品牌（01.4）

- 11个语言 `strings.xml` 的16处显示值：中/繁“极氪”→“极越”；外文 `Zeekr`→`JiYue`、`ZEEKR`→`JIYUE`。不改 `settings_zeekr_*` key。
- AirPlay/OEM可见标签默认与字段初值 `Zeekr`→`极越`；旧偏好中 `Zeekr`/`极氪`/`極氪` 默认标签读取时迁为 `极越`，其它自定义值保留。core可见诊断 `Saved JiYue…`、`JiYue Cockpit v8`。
- 删除未被引用的Zeekr001车图及public/R死声明；通用无商标媒体图标 `ic_zeekr_media_source`保留内部名。
- 有意保留 `com.zeekr.*` OEM服务包、`Zeekr*` 类/方法、`zeekr_*` 偏好键、资源名与日志tag等兼容标识；它们不是可见品牌，二进制仍能搜到。详见 `tooling/rebrand_zeekr_to_jiyue.py` 与历史报告。

### 小宇宙 Companion SDK 1.0.0（Adapter-only）

- 官方附件单JAR经D8进`classes3.dex`；未同时导入AAR、未复制AIDL/常量、未混入1.2.1类。三DEX defined交集0。
- `SimoAdapterService` 导出 `adapter.DISCOVER`、`PROTOCOL=1`、`CAPABILITIES=0`、`START_STICKY`；正常打开ROBOPlay或Host冷启动Service都幂等`ensureStarted()`；构造/connect/缓存/Binder在独立worker。只注册Adapter，不播放、不抢音频焦点、不注册第二媒体会话。
- 未声明/实现播放、歌词、主题、诊断、生命周期、全屏、语音/TTS联动；真实Host发现/注册未实车验证。

### 手动更新中心（交互修复见上，校验逻辑不变）

- 独立 `com.roboplay.jiyue.JiYueUpdateActivity`。打开只读本机信息/诊断，不发网络请求；点“检查”才匿名GET自身公开GitHub `releases/latest`，核对非草稿/预发布、manifest、包名、更高versionCode、资产URL属本仓库。
- 点“下载”才写 `cache/update/`（≤64MiB），manifest与`SHA256SUMS.txt`同名条目及实算APK SHA-256全部一致；失败删除不交安装器。
- 点“安装”才PackageManager预检可解析、同包名、versionCode与清单一致且递增、签名证书摘要等于已装；通过后由私有只读provider+临时`content://`授权交系统安装器由用户确认，不静默安装/卸载。
- 无GitHub登录/Token输入；发版仅电脑侧授权连接器。原ZkPlay旧更新已停用，只认 `mengkai0930-hub/ROBOPlay-JiYue01`，不回退DiPlay或上游。**46005更新中心点不动，所以本次需手动覆盖46006；修好后后续能否车机内更新仍待实测。**

### 音视频/车辆与延迟

- 未改 `zkplay-audio`/`zkplay-video`/`zkplay-vehicle` 解压模块字节，未新增转码/缩放/拷贝/逐帧日志，未改MediaCodec/Surface/AudioTrack/低延迟设置或车辆信号。
- 无iPhone/CarPlay实车测试数据，**不声称更低延迟或明显优于DiPlay**。本轮修复窗口/输入对齐是使用前提，不把静态未增环节当性能结论。

## 复现与持续发版

```text
adaptation/src/com/roboplay/jiyue/  Java适配层（JiYueRuntime、ResponsiveLayout、JiYueUpdateActivity、更新器、SimoAdapterService）
tooling/build_release.py             javac→D8→apktool→加classes3.dex→zipalign→apksigner（不打印口令）
tooling/audit_dex.py                  DEX定义/SDK指纹/重复审计
tooling/rebrand_zeekr_to_jiyue.py     01.4可见品牌替换/迁移/死插画清理（幂等）
tooling/apply_smali_patches.py        上游core生命周期/启动Hook等补丁依据
tooling/rebuild_bundle.py             重打core bundle（保持audio/video/vehicle原字节）
tooling/publish_release.py            仅发布到ROBOPlay-JiYue01并匿名回下载验证
verification/                         实测日志/字节码审计/历史/公开下载JSON
dist/                                 APK、SHA256SUMS、update-manifest、release notes、源码归档
```

后续从项目根运行 `tooling/build_release.py --original-apk <原APK> --version <新version>`，递增 `apktool.yml` versionCode并同密钥签名。签名材料只在本地 `signing/`，丢失则无法再覆盖升级，应离线备份。公开归档是适配层/补丁工具/测试与含改动APK，不是上游完整工程；许可证GPL-3.0-or-later/上游GPL+AGPL署名保留，完整对应源码义务仍归原发布方。

## 实车复验重点

1. 覆盖安装46006后先打开“ROBOPlay 极越01 更新”：应正常宽度、文字按钮可读且全部在窗口内；诊断新增 `系统实际授予窗口: currentWindowMetrics=[…] decor=… visible=[…]`。
2. 点检查应立即出现状态变化；若仍异常，请拍清晰显示新诊断行的照片，并尽量附 `adb shell dumpsys window windows`（com.zkplay.zcar窗口段）、`dumpsys activity activities`、`wm size/density`、`logcat`（`ROBOPlayJiYue`、`AndroidRuntime`、`ViewRootImpl`、`PackageInstaller`）。
3. 再验主ROBOPlay/CarPlay是否完整留在系统给它的窗口里、触控反馈与音画；小宇宙Host发现、更新下载安装真实闭环仍需实机确认。只许驻车P挡安全测试，不碰智驾/制动等安全域。
