# ROBOPlay · 极越 01 独立适配

> **项目沿革：** 最初名为 ZkPlay 极越适配项目，随后更名 **ROBOPlay**。本仓库是更名后的正式主页。
> ROBOPlay 基于用户提供的 `ZkPlay 0.4.6.apk` 二进制作独立适配；`ZkPlay`、`xcertplay`、`DiAuto` 作为上游/设计来源事实保留，不使用 DiPlay 的包名、签名、更新源或构建产物。

## 交付状态（2026-12-23，roboplay01.4 / 46005）

- **当前构建**：在 01.3（按操作者附件官方 Simo Companion SDK 1.0.0 重接）基础上，将软件内**用户可见的极氪/Zeekr 品牌字样换成极越/JiYue**，删除一个未被任何代码/布局引用的 Zeekr 001 车顶视图装饰资源，重新汇编 core、重建资源并签名。版本 `0.4.6-roboplay01.4 / 46005`，沿用独立 RSA3072 密钥与包名 `com.zkplay.zcar`，可由 `roboplay01.3 / 46004` 等同签覆盖升级。
- **品牌替换范围**：11 个 `strings.xml`（默认 + 10 语言）中 16 处旧品牌 token；AirPlay 默认可见 OEM 标签和 Host Activity 直接初始化值改为 `极越`；旧偏好里保存的 `Zeekr`/`极氪`/`極氪` 默认标签迁移为 `极越`（自定义标签保留）；core 两处可见诊断/版本说明改为 `JiYue`。详见下文和 [`verification/适配验证报告.md`](verification/适配验证报告.md)。
- **有意保留的技术标识**：`com.zeekr.mediacenter`/`com.zeekr.sdk.*` 服务包名、`Zeekr*` 上游类/方法名、`zeekr_lyrics` 等 SharedPreferences key、资源标识名及日志 tag 不作为界面品牌改成极越；它们是既有接口/存储/反射契约，盲改会破坏媒体状态、歌词/兼容设置或 OEM 服务绑定。最终仍能在二进制中搜到这些内部词，不等于界面仍显示极氪。
- **沿用能力**：小宇宙仍为官方 SDK 1.0.0 JAR 生成的 Adapter-only `classes3.dex`（`PROTOCOL=1`、`CAPABILITIES=0`）；原 ZkPlay 投影/解码/音频链路保持；独立“ROBOPlay 极越01 更新”手动更新中心保留；未虚报任何播放/歌词/语音/全屏联动。
- **证据边界**：本地无 Android 设备/模拟器/iPhone；本轮只做源码替换、重建、静态 APK/资源/DEX/签名审计与 JVM 主机回归。**46005 未实车运行或与真实小宇宙 Host 联调**；实车显示、OEM 主题可读性、窗口位置/无遮挡、CarPlay 延迟、小宇宙发现、车机内更新闭环均未实机验证。

## 版本与产物

| 项目 | 值 |
|---|---|
| 产品名 | **ROBOPlay** |
| 包名 | `com.zkplay.zcar`（上游安装身份不变） |
| versionName | `0.4.6-roboplay01.4` |
| versionCode | `46005`（可由 `46004`、`46003`… 同签升级；上游为 1307） |
| APK | [`ROBOPlay-JiYue01-0.4.6-roboplay01.4.apk`](dist/ROBOPlay-JiYue01-0.4.6-roboplay01.4.apk) |
| 大小 | 11,720,641 字节 |
| APK SHA-256 | `6ef8c64be9372b25900299eb3160f113bb4b21e880398e162a47701abff17138` |
| 签名 | APK v2 + v3；RSA 3072；证书 SHA-256 `2cbef0513787e64a91335b560b11656430dbfccc1b6358a3b52d5b3b4b08ba7d` |
| 包内架构 | `arm64-v8a`、`armeabi-v7a` |
| SDK | min 24 / target 37 / compile 37 |
| 小宇宙 SDK | 官方 `simo-companion-sdk-1.0.0.jar`，SHA-256 `dd65f3d7b2f30f5d8be7040a2016c39d219380f8bd2270abf81db8d65a62c5a9`（与操作者附件 `SHA256SUMS` 一致） |
| `classes3.dex` | 126,992 字节；SHA-256 `4e32320d3a7ca976c124da510a64dd8046e3978b74c5e5c15a3f974832687cf1`（与 01.3 相同） |
| 重汇编 core DEX | 4,490,372 字节；SHA-256 `c6d26ed3711ca0b86fae5ce0d4ab8587a773618f65854f37b582f8e0acc92c28` |
| 重打 `zkplay-base.zkbundle` | 2,094,214 字节；SHA-256 `e70f2a28b5bcfa9073a9bf19bd06e6eb642d09cd54c6f0c917a693af414ff887`；audio/video/vehicle 模块解压字节仍为上游原样 |
| 原 APK | 11,805,050 字节；SHA-256 `9ae9f79e86cab9da87c4ef4f1d4181856f498d2a370c93015fe0014b2fbd0db4` |
| 仓库 | <https://github.com/mengkai0930-hub/ROBOPlay-JiYue01> |
| 当前 Release | <https://github.com/mengkai0930-hub/ROBOPlay-JiYue01/releases/tag/v0.4.6-roboplay01.4> |
| 历史 Release | `v0.4.6-roboplay01.3`（46004，小宇宙 SDK1.0.0）；`v0.4.6-roboplay01.2`（46003，UI 可读性）；`v0.4.6-roboplay01.1`（46002）；更早 `ZkPlay-JiYue01 v0.4.6-jiyue01.1`（46001，迁移镜像） |

最终公开回下载/匿名哈希结果见 [`verification/public-release-download.json`](verification/public-release-download.json)、GitHub Release digest 与 `SHA256SUMS.txt`。源码归档不把自身哈希写进包内，避免循环依赖。

## 极氪 → 极越 可见品牌替换（roboplay01.4）

### 已替换

1. **全部语言资源字符串（16 处）**：不改资源 key，只改显示值。
   - `values`（默认英文）：`Lyrics in the Zeekr media center` → `Lyrics in the JiYue media center`；`Zeekr media source compatibility (experimental)` → `JiYue media source compatibility (experimental)`。
   - `values-zh-rCN`：`极氪媒体中心歌词` → `极越媒体中心歌词`；`极氪普通媒体兼容模式（实验性）` → `极越普通媒体兼容模式（实验性）`；USB 自动确认说明里“极氪等 …车机/车载系统”两处 → `极越等 …`。
   - `values-zh-rTW`：`極氪媒體中心歌詞` → `極越媒體中心歌詞`；`極氪一般媒體相容模式（實驗性）` → `極越一般媒體相容模式（實驗性）`。
   - 其余 ar/es/it/ja/ko/ru/tr/uk 的媒体兼容模式值中 `Zeekr`/`ZEEKR` → `JiYue`/`JIYUE`；未带品牌的译文不画蛇添足。
2. **AirPlay/OEM 可见标签**：`AirPlayPersistence.loadOemLabel` 默认值与 `CarPlayHostActivity` 字段初始值 `Zeekr` → `极越`（该值在设置项、预览文本并进入 `AirPlayConfig`）。升级兼容：若旧 SharedPreferences 的 `oem_label` 为 `Zeekr`（忽略大小写）、`极氪` 或 `極氪`，读取时迁为 `极越`；用户自己设的其它名字保留。
3. **core 可见诊断/版本文案**：`Saved Zeekr media source (next connection):` → `Saved JiYue media source (next connection):`；`UI revision: Zeekr Cockpit v8` 与 `ZkPlayChrome.REVISION` → `JiYue Cockpit v8`。
4. **品牌插画清理**：原包 `res/drawable-nodpi/zeekr_001_top.webp` 是 Zeekr 001 俯视车图。对全量 smali、core 及所有解码资源检查名称/16进制资源 ID `0x7f06009d`，仅其自身 `public.xml` 与 `R$drawable` 声明引用，无任何代码/布局引用；已删除图片、`public.xml` 条目与 `R$drawable.zeekr_001_top` 死字段，APK 体积随之减少。`ic_zeekr_media_source.png` 实际可见内容是通用叠卡/播放图标、不含 Zeekr 字样或商标，仍作为运行时媒体状态图标保留（内部名不改）。
5. **可复现脚本**：[`tooling/rebrand_zeekr_to_jiyue.py`](tooling/rebrand_zeekr_to_jiyue.py) 固化资源/可见字符串/迁移补丁与死插画清理；重复运行幂等。

### 未改及原因（不是漏改界面字样）

- `ZeekrMediaCenterAdapter`、`ZeekrSessionProtocol`、`ZeekrVehicleSignals` 等类与 `loadZeekrMediaSource` 等方法被上游反射/字节码直接引用；`com.zeekr.mediacenter`、`com.zeekr.sdk.*`、`ecarx.xsf...ZeekrMediaCenterService` 是车机 OEM 服务接口包名，不能改成极越名字。
- `zeekr_lyrics`、`zeekr_media_compatibility`、`KEY_ZEEKR_*` 等偏好键若改会让既有用户设置丢失；`settings_zeekr_*`、`zeekr_artwork_paths`、`ic_zeekr_media_source` 是资源/XML/Provider路径标识，非可见文案。
- `zeekr`/`zeekr-focus-check`/`zeekr-card` 等日志/标签用于排障；`Zeekr`/`极氪`/`極氪` 在 core 中还作为旧默认标签迁移的比较常量存在，不展示给用户。
- 因此最终清单/DEX 残留审计按技术身份与可见品牌分开报告，不把内部词残留虚报为“APK 完全不含 Zeekr 字符串”。

## 小宇宙 Companion SDK 1.0.0（Adapter-only，自 01.3 起）

- 仅用附件官方 JAR 参与 javac/D8；未同时导入 AAR，未复制 AIDL/常量/Host 私有类，未混入 1.2.1 独有类。D8 定义审计：`classes3.dex` 143 个定义类 = 25 适配/合成 + 118 SDK 相关，三 DEX defined 集合互不重叠。
- `com.roboplay.jiyue.SimoAdapterService` 导出 `adapter.DISCOVER`，`PROTOCOL=1`、`CAPABILITIES=0`，`START_STICKY`；正常打开 ROBOPlay 顶层 Activity 或 Host 冷启动该 Service 都会幂等 `ensureStarted()`；SDK 构造、connect、缓存、回调均在其独立 worker。
- 不声明/实做播放、歌词、外观、主题、透明度、诊断、生命周期、全屏、语音/TTS；不抢音频焦点、不注册第二媒体会话。未与真实 Host 联调，不声称发现/注册成功。

## 第 2、3 屏与低延迟边界

- `JiYueGeometry`：6480×960 全屏只请求 `(2160,0,6480,960)` 即左起第 2、3 屏；逻辑 4320 填满；2160/2032/2183 单窗/窄屏安全回退当前画布。
- `JiYueRuntime.applyActivityWindow()` 在 `DiPlayActivity`/`CarPlayHostActivity` 的 `onCreate/onResume` 仅改应用自身 Window 参数；不强制全屏、不隐藏原车顶栏/Dock/系统栏、不改车辆信号。投影宿主 `startOwnScreen()` 使用 `ActivityOptions.setLaunchBounds()`，被拒绝回退普通启动；日志仅生命周期变化。
- 原始 `zkplay-audio`/`zkplay-video`/`zkplay-vehicle` 模块解压字节未改；MediaCodec/Surface/AudioTrack/低延迟设置未碰。本轮只改品牌与 core 文本，更不新增每帧处理。但**没有同车同 iPhone 实测数据，不声称明显优于 DiPlay**；原上游在 4320 超宽协商/设备上的真实延迟仍待验收。

## 手动更新中心（逻辑未变）

- 独立图标 **“ROBOPlay 极越01 更新”**（`com.roboplay.jiyue.JiYueUpdateActivity`）；普通打开只读本机信息，不发网络请求，不自动检查/下载/安装。
- 点检查才匿名 GET `https://api.github.com/repos/mengkai0930-hub/ROBOPlay-JiYue01/releases/latest`，要求非 draft/prerelease、读 manifest、包名 `com.zkplay.zcar`、versionCode 更高、资产 URL 属 ROBOPlay 仓库。
- 点下载才落 `cache/update/`（≤64 MiB），manifest 与 `SHA256SUMS.txt` 同名条目及实算 APK SHA-256 三者一致才继续；失败删除不交安装器。
- 点安装才 PackageManager 预检可解析、同包名、versionCode 与清单一致且递增、签名证书摘要等于已安装版本，再以私有只读 provider 临时 `content://` 授权交系统安装器由用户确认；不静默安装/卸载。
- 不含 GitHub 登录/Token；发版只在电脑侧授权连接器完成。原 ZkPlay 在线/后台上游更新已停用（返回 null/开关恒 false），只保留此手动中心。官方原签与本适配签名不同，首次需用户备份后自行卸载重装；同签 ROBOPlay 版本间才可覆盖。车机网络可达性/系统安装确认未实机测。

## 结构与复现

```text
adaptation/src/com/roboplay/jiyue/   适配层 Java（窗口桥、更新中心、Simo Adapter）
tooling/build_release.py             javac→D8→apktool→加 classes3.dex→zipalign→apksigner
tooling/rebrand_zeekr_to_jiyue.py    可见极氪→极越品牌替换 + 旧标签迁移 + 死插画清理
tooling/audit_dex.py                 DEX defined-class/SDK版本/重复定义审计
tooling/apply_smali_patches.py       原 core 窗口/bounds/旧更新隔离补丁
tooling/rebuild_bundle.py            重打 core 并更新完整性清单，其他模块保留原字节
tooling/rebrand_resources.py         之前 ZkPlay→ROBOPlay 可见资源更名（保留上游署名）
tooling/rebrand_smali_brand.py       之前仅安全显示字面替换
tooling/publish_release.py           仅发到 ROBOPlay-JiYue01 并无认证回下载验证
docs/                                上游/延迟、实车验收、发版说明
verification/                        实测日志、品牌/DEX/Manifest/签名审计、历史
dist/                                当前 APK、SHA256SUMS、清单、release notes、源码归档
```

本轮 core 修改后在本地用 smali 3.0.9 + Guava runtime 重汇编（`java -cp "tooling/smali/*;guava.jar;failureaccess.jar" com.android.tools.smali.smali.Main assemble -a 24 ...`），随后 `rebuild_bundle.py`、更新 `apktool.yml` 为 `46005 / 0.4.6-roboplay01.4`、运行 `build_release.py`。脚本校验原 APK/SDK SHA-256、拒绝意外 DEX 名、不打印口令；签名材料仅本地 `signing/`，不在仓库/归档/APK/日志。公开归档包含适配源码、补丁工具与含改动的 APK；上游完整工程源码未取得，见许可证与验证报告披露。

## 许可证与证据边界

- 适配层源码 GPL-3.0-or-later；输入 APK“关于”说明基于 GPL-3.0 xcertplay、界面遵循 AGPL-3.0 DiAuto 设计，保留并扩展署名。不能拿 shilapi/xcertplay 或 DiPlay 的源码冒充 ZkPlay 完整源码；完整上游义务仍需原发布方满足。
- 本地重建含对壳接受重打 core 完整性入口的适配；未绕过付费/远程授权，详见证报告。知识库群聊截点 2026-12-22 11:39 无 ZkPlay 条目，不拿其它产品记录背书。
- 所有“通过”仅指本机 JVM/静态工具实测；未做极越实车、小宇宙、iPhone/CarPlay 或系统安装器实测，详见 [`docs/实车验收清单.md`](docs/实车验收清单.md)。
