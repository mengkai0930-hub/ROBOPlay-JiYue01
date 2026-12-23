# ROBOPlay 极越01 0.4.6-roboplay01.5（实车错位/点不动修复）

本版针对实车反馈：**界面显示为一条错位窄列，点按钮没有反应**。上一版 `roboplay01.4 / 46005` 已在实车被拍到该问题；本版回退了会把应用窗口改坏的强制几何代码，并把更新中心改成按车机**实际授予的窗口**自适应布局。包名仍 `com.zkplay.zcar`，沿用同一把 RSA3072 密钥；versionCode `46006`，可直接同签覆盖 46005。小宇宙官方 SDK 1.0.0 Adapter-only 与 01.4 的极氪→极越可见品牌替换均保留。

## 为什么会错位/点不动

1. **应用越权强改 Activity Window 几何**：01.1–01.4 的 `JiYueRuntime.applyActivityWindow()` 在每个顶层 Activity `onCreate/onResume` 把 WindowManager.LayoutParams 的 `x=2160, width=4320, height=960, gravity=TOP|START` 写死；`startOwnScreen()` 还给投影宿主强塞 `ActivityOptions.setLaunchBounds(2160,0,6480,960)`。普通 Activity 的实际任务/窗口边框由极越 OEM 窗口管理器决定，客户端写这些字段并不会让真实窗口和输入区域跟着变；实车照片显示更新中心只剩错位窄列、内部控件被裁切，点击坐标无法命中按钮。旧的“屏幕诊断”只回显了这些**请求值**，所以纸上看起来是 `4320x960`，并不代表实际窗口。
2. **更新中心按错误的宽度设计**：旧 `JiYueUpdateActivity.buildUi()` 用 `DisplayMetrics.widthPixels` 推算固定内容列宽度（上限1320dp）再塞进居中 FrameLayout；当实际窗口比这个逻辑宽度小得多时，列被裁切，检查按钮只在窗口外/边缘露出，触摸不响应。01.2 当时只改了颜色/字号，没有解决更根本的窗口与尺寸来源错误。

以上是实车照片+代码级对应可确定的问题；没有 adb `dumpsys` 无法再区分 OEM 给的具体默认窗口边界，本版不伪造实车测量数值。

## 本版实际修改

- **`JiYueRuntime.applyActivityWindow()` 不再改任何窗口属性**：不再调用 `window.setAttributes(lp)`、不写 x/y/width/height/gravity，不加/清 Window flags。方法名保留是因为 core 生命周期 Hook 仍调用它；现在只做幂等小宇宙 Adapter 初始化与一次生命周期诊断日志，不触碰界面布局/解码/音频。
- **`startOwnScreen()` 回退普通 `activity.startActivity(intent)`**：不再调用 `ActivityOptions.makeBasic()/setLaunchBounds`。视频/音频/车辆模块未重打，core 品牌补丁不变。
- **更新中心自适应真实窗口**：`JiYueUpdateActivity.buildUi()` 的 ScrollView 子列改为 `MATCH_PARENT`，监听 ScrollView 实际测量宽度，用纯 Java `ResponsiveLayout.outerPadding(actualWidth, basePadding, maxColumn)` 只在宽窗增加左右对称外边距；窄窗保留基础边距，让所有文字/按钮位于真实可达区域。移除“按整块物理屏/请求屏宽计算固定像素列”的代码。
- **按钮仍显式高对比配色**：保留自绘 `GradientDrawable`、清除 OEM tint、禁用态可读；检查按钮默认启用。现在控件不会再跑到窗口外，点击区域与绘制来自同一个实际 View，无需坐标补偿/巧办法。
- **诊断改为真实观测**：`diagnosticSummary()` 显示物理显示模式之外，还显示 `WindowManager.getCurrentWindowMetrics()`、`decor` 测量宽高、`getWindowVisibleDisplayFrame` 的实际结果，并在首帧布局后刷新一次；不再把请求的 `(2160,0,6480,960)` 冒充实际窗口。
- **安全回退优先**：本版由车机/桌面按其规则给 ROBOPlay 普通窗口（可能是中间单屏或其它系统选定区域），应用不再强占第2、3屏。原先的2、3屏目标只是未验证的客户端请求，实车已证明会坏；后续若确需两屏，应由经验证的系统窗口容器/公开宿主入口提供真实边界，不能用 lp 强写重演此 bug。

## 构建与实测

- javac/D8/apktool 2.11.1/zipalign/apksigner 全部退出0；v2+v3 通过，证书 SHA-256 仍 `2cbef0513787e64a91335b560b11656430dbfccc1b6358a3b52d5b3b4b08ba7d`。
- `aapt2`：`com.zkplay.zcar`、versionCode `46006`、versionName `0.4.6-roboplay01.5`、label `ROBOPlay`、两个 launcher、arm64-v8a/armeabi-v7a。
- 编译后适配层字节码实测（`javap -c -p`）：`setAttributes`/`WindowManager.LayoutParams` 写入 0 处、`setLaunchBounds`/`ActivityOptions` 0 处、旧 `getDisplayMetrics().widthPixels` 布局路径 0 处；只剩 `getCurrentWindowMetrics`/`getWindowVisibleDisplayFrame` 的只读诊断，以及 updater安装Intent的 `Intent.addFlags`（无关窗口）。
- `classes3.dex` 128,488 B，SHA-256 `43bd2c1bca95b3622e1473c0dc8e052dbcd73305d05d010ecdba0c2c5d873f84`；定义146类 =28适配/合成 +118 SDK；三 DEX defined 交集0，SDK仍官方1.0.0无1.2.1独有类。`classes.dex`/`classes2.dex`与`zkplay-base.zkbundle`保持01.4值，极氪→极越可见品牌仍在。
- JVM主机断言 **47/47通过**（原36 + 新增11项ResponsiveLayout窄窗/单屏/宽屏/6K/奇偶/极小窗边界）。测试是纯JVM，不冒充Android渲染或实车点击测试。
- 最终 APK：**11,720,641 B**，SHA-256 `5717f94cac79862b20206f3f391da882a5de6ae8047b11dc4ea8b65dd4c83ef4`。
- 公开Release回下载结果见仓库`verification/public-release-download.json`；电脑校验不等于车机已通过。

## 请这样复验（仍属未实车验证）

- 46005 的按钮点不动时车机内更新器也可能用不了；本次请用你原来装包的方式（应用管家/ADB/文件管理）**直接覆盖安装** `ROBOPlay-JiYue01-0.4.6-roboplay01.5.apk`，同签名不必卸载，不清数据。
- 先打开 **ROBOPlay 极越01 更新**：应看到正常可读的窗口而非小斜条；顶部诊断新增“系统实际授予窗口/系统当前授予… decor=… visible=…”。分别点返回、检查更新，按钮应立即有按压/状态变化；下载/安装只在状态可用时启用。若仍错位，请拍一张包含新诊断行的清晰照片并尽量提供 `adb shell dumpsys window windows | grep -A... com.zkplay.zcar` 或 `dumpsys activity`，这次诊断会显示真实窗口值。
- 再打开 ROBOPlay 主界面连 CarPlay 验证是否完整留在车机授予的窗口内、触控/音画是否随窗口对齐。本环境仍无Android设备/iPhone；是否彻底解决、默认窗口落在哪块屏、Dock遮挡与延迟需你实车确认，不提前宣称通过。
- 已知取舍：不再强制第2、3屏跨度；如果 OEM 默认只给某一单屏，本版接受该单屏以保证显示完整和可点。小宇宙实车发现/注册、播放联动、车机内下载→系统安装闭环仍未实机验证。
