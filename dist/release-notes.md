# ROBOPlay 极越01 0.4.6-roboplay01.4

本版按操作者要求，把软件内面向用户的 **极氪 / Zeekr** 品牌名称换成 **极越 / JiYue**。仍为 ROBOPlay 极越 01 独立适配，Android 包名 `com.zkplay.zcar`，沿用同一把独立 RSA3072 密钥；versionCode `46005` 可由已装 `0.4.6-roboplay01.3 / 46004` 等同签覆盖升级。小宇宙仍用操作者附件官方 Simo Companion SDK 1.0.0 JAR，Adapter-only 接线不变。

## 本次改变

- **11 个语言资源文件共 16 处旧品牌 token**：
  - 简体中文：“极氪媒体中心歌词”→“极越媒体中心歌词”；“极氪普通媒体兼容模式（实验性）”→“极越普通媒体兼容模式（实验性）”；USB 自动确认说明中两处“极氪等…”→“极越等…”。
  - 繁体中文：“極氪…”两处→“極越…”。
  - 默认英文与 ar/es/it/ja/ko/ru/tr/uk 译文：可见的 `Zeekr`→`JiYue`、`ZEEKR`→`JIYUE`。只改显示值，不改 `settings_zeekr_*` 等技术资源 key。
- **AirPlay/OEM 可见标签**：`AirPlayPersistence.loadOemLabel` 默认值和 `CarPlayHostActivity.oemLabel` 初始值由 `Zeekr` 改为 `极越`。升级兼容：旧偏好保存的默认 `Zeekr`（大小写不敏感）/`极氪`/`極氪` 读取时迁移为 `极越`，用户自定义其它名字保持不变。
- **core 可见诊断/版本名**：`Saved Zeekr media source (next connection):`→`Saved JiYue media source (next connection):`；`UI revision: Zeekr Cockpit v8` 与 `ZkPlayChrome.REVISION`→`JiYue Cockpit v8`。
- **删除极氪专属插画**：原包 `res/drawable-nodpi/zeekr_001_top.webp`（Zeekr 001 俯视车图，294,000 B）在全部 smali、布局及解压资源中均无业务引用，仅有自己的 public/R 声明；连同 dead `public.xml` 条目和 `R$drawable.zeekr_001_top` 字段删除。`ic_zeekr_media_source.png` 是实际可见无商标的通用叠卡/播放图标，仍作运行时媒体状态图标保留。APK 因此由 12,015,636 B 降到 **11,720,641 B**。
- **内部技术名有意保留**：`com.zeekr.mediacenter`/`com.zeekr.sdk.*` OEM 服务包名、`ZeekrMediaCenterAdapter` 等上游类/方法名、`zeekr_lyrics` 等 SharedPreferences key、`settings_zeekr_*` 资源名、provider路径、日志tag，以及用于迁移旧标签的匹配常量。它们不是界面可见品牌；盲改会破坏反射、媒体状态/设置读取或 OEM 绑定。**二进制中仍可搜到这些内部词，不等于界面仍显示极氪；本版不声称 APK 全字符串无 Zeekr。**

## 构建与实测

- 补丁脚本 `tooling/rebrand_zeekr_to_jiyue.py` 精确锚点成功，重复运行幂等无重复改动；源码/编译资源已审计。
- 用 smali 3.0.9 重汇编 core：4,490,372 B，SHA-256 `c6d26ed3711ca0b86fae5ce0d4ab8587a773618f65854f37b582f8e0acc92c28`；重打 `zkplay-base.zkbundle`：2,094,214 B，SHA-256 `e70f2a28b5bcfa9073a9bf19bd06e6eb642d09cd54c6f0c917a693af414ff887`。`zkplay-audio`/`zkplay-vehicle`/`zkplay-video` 解压模块字节与原始上游完全相同，仅 core 重打。
- javac/D8/apktool 2.11.1 重建、zipalign -p 4、apksigner 均退出0；v2+v3 验签通过，证书 SHA-256 `2cbef0513787e64a91335b560b11656430dbfccc1b6358a3b52d5b3b4b08ba7d`。`aapt2`：`com.zkplay.zcar`、`46005`、`0.4.6-roboplay01.4`、label `ROBOPlay`、arm64-v8a/armeabi-v7a。
- `aapt2 dump resources` 编译产物：旧品牌 token 仅剩9行技术资源名/路径（`ic_zeekr_media_source`、`settings_zeekr_*`、`zeekr_artwork_paths`），无旧品牌显示值；对应新中/繁/英/日等值已编译进 `resources.arsc`。新 core DEX 可见字符串已是 JiYue/极越；剩余 `Zeekr*` 为类/方法/key/tag 或旧标签迁移比较常量（不显示）。
- 小宇宙回归：`classes3.dex` 仍为官方 SDK 1.0.0 D8 产物，126,992 B，SHA-256 `4e32320d3a7ca976c124da510a64dd8046e3978b74c5e5c15a3f974832687cf1`，证书/Adapter-only不变；三 DEX defined 集合零重叠，无1.2.1独有类。`classes2.dex` 因删除 R 死字段轻微变小，不影响资源。
- JVM 主机断言 **36/36** 通过（纯逻辑回归，未改其代码）。
- 最终 APK：**11,720,641 B**，SHA-256 `6ef8c64be9372b25900299eb3160f113bb4b21e880398e162a47701abff17138`。

## 未验证边界

- 无 Android 设备/emulator/iPhone；**本版未实车运行**。无法以本地静态审计代替在极越 01 上确认中文/各语言字体渲染、默认 OEM 标签可见位置、旧车机偏好迁移实测、OEM 主题布局、窗口位置/遮挡/触控与车机内升级安装；请实车打开设置/更新中心看“极越/JiYue”新标签并留截图/log。
- 小宇宙真实 Host 发现/注册、播放等联动未实装/未联调；CarPlay 延迟无实车数据，不声称明显优于 DiPlay。
- 公开 Release 匿名回下载以本仓库 `verification/public-release-download.json` 为准；电脑回下载校验不等同车机内点按安装成功。完整证据与限制见 `verification/适配验证报告.md`。
- 原 ZkPlay 完整源码未取得；本归档提供独立适配层、可复现补丁/构建脚本、测试日志与含改动的 APK，保留 GPL/AGPL 上游署名义务。
