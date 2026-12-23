# ROBOPlay 发布与后续更新

## 1. 更名后的固定身份

- 产品/项目：**ROBOPlay**；本适配层/补丁/新版本产物使用 `ROBOPlay-JiYue01`。
- 上游基线仍是用户提供的 `ZkPlay 0.4.6.apk`（SHA-256 `9ae9f79e…bd0db4`）；ROBOPlay 不是另一款上游，不把 ZkPlay 的版权/许可证冒充为自己的。
- Android 包名：`com.zkplay.zcar`（保留原安装身份）。当前发布 versionName `0.4.6-roboplay01.2`；versionCode `46003`（实车照片版 `roboplay01.1 / 46002` 为前一版，可由本版同签覆盖）。
- 新仓库：<https://github.com/mengkai0930-hub/ROBOPlay-JiYue01>（公开）。
- 当前 Release tag：`v0.4.6-roboplay01.2`；名称 `ROBOPlay JiYue 01 0.4.6-roboplay01.2`。
- Assets：`ROBOPlay-JiYue01-0.4.6-roboplay01.2.apk`、`SHA256SUMS.txt`、`update-manifest.json`、`ROBOPlay-JiYue01-0.4.6-roboplay01.2-adapter-source.zip`。
- APK 大小 12,044,507 字节，SHA-256 `397159cf94899d00cf4e9c91df247c935be5ce6581e632e2e5c05d7184554f6a`（以最终 Release 回下载实测为准）。
- 签名：沿用 ZkPlay JiYue01 的独立 RSA3072 稳定密钥，APK v2+v3；证书 SHA-256 `2cbef0513787e64a91335b560b11656430dbfccc1b6358a3b52d5b3b4b08ba7d`。证书主题仍带旧名 `CN=ZkPlay JiYue 01 Community Build`，是为了让已装 v1 同证书覆盖升级；不重新生成密钥，不破坏更新链。
- 私钥/密码只在本地 `roboplay-jiyue/signing/`；不在 GitHub/APK/归档。与 DiPlay 密钥完全不同；不得发给第三方。离线备份整个 signing 目录。

## 2. 本次 ROBOPlay 更名实做步骤

1. 工程目录 `zkplay-jiyue` → `roboplay-jiyue`；适配 Java 包 `com.zkplay.jiyue` → `com.roboplay.jiyue`，文件位于 `adaptation/src/com/roboplay/jiyue`。`UpdaterCore.PRODUCT="ROBOPlay"`、`REPO="ROBOPlay-JiYue01"`、`PACKAGE_NAME` 保留 `com.zkplay.zcar`。
2. 可见资源：`python tooling/rebrand_resources.py .`。只处理 `res/values*/strings.xml` 的值行与 `assets/settings-*.html`，不改资源名/格式；原英文/中文署名手工扩写为 ROBOPlay 独立适配 ZkPlay 的说明。结果 11 个语言文件+2 HTML，共 2,150+ 字样；`app_name=ROBOPlay`。
3. 品牌字面：`python tooling/rebrand_smali_brand.py analysis/smali-core apktool-base/smali apktool-base/smali_classes2`。只改 `const-string` 白名单；保留类名 `ZkPlayShell*`、包名 `com.zkplay.*`、`X-ZkPlay-*` 协议头、小写存储键、模块 ID、许可证署名。核心壳中英文可读提示/关于/诊断目录等品牌更新；搜索确认未改协议头。
4. 更新核心：从原 core dex 的干净 baksmali 副本 `analysis/smali-core-fresh` 运行 `tooling/apply_smali_patches.py`（helper 类型为新 `Lcom/roboplay/jiyue/JiYueRuntime;`）与 `rebrand_smali_brand.py`（100 处品牌字面），避免对已补丁 smali 重复注入。用官方 smali 3.0.9 重汇编 `build/zkplay-core-roboplay01-from-scratch.dex`（SHA-256 `d60bc27d…58ec93`），`tooling/rebuild_bundle.py` 重打 `build/roboplay-base.zkbundle`（SHA-256 `f9036fe7…f1d3`）并替换 `apktool-base/assets/bootstrap/zkplay-base.zkbundle`。core bundle 完整性清单随哈希更新；audio/video/vehicle 仍原字节。
5. apktool `apktool.yml` 设 `versionCode: 46002`、`versionName: 0.4.6-roboplay01.1`。Manifest 组件类名/provider authority 换为 `com.roboplay.jiyue.*` 与 `com.zkplay.zcar.roboplay-update`，Activity 标签 `ROBOPlay 极越01 更新`；Android 包名仍 `com.zkplay.zcar`。中英文原更新入口文案改为指向 ROBOPlay。`apktool b apktool-base …` 重建。
6. javac target8 + 官方 SDK jar → `build/classes` → jar → D8 release min-api24 输出 `build/dex/classes.dex`（156,596 B），追加为 APK `classes3.dex`；zipalign -p 4；用原独立 PKCS12 密钥 apksigner v2/v3 签名。复核 `aapt`/`apkanalyzer`/`apksigner`/DEX 标记/清单哈希。
7. 主机断言 `tests/com/roboplay/jiyue/AdaptationCoreSelfTest.java`：编译 `RoboPalette`,`JiYueGeometry`,`UpdaterCore`,测试并运行。更名首发为24/24；实车照片后加入12项配色对比度回归，当前 **36/36** 通过（含产品身份、拒绝旧 ZkPlay 仓库、WCAG 深/浅色可读性）。
8. 创建独立公开仓库 `ROBOPlay-JiYue01`，以 Connector 同用户进程临时内存令牌通过 `tooling/publish_release.py` 推源码并发布；先上传全部资产后取消草稿，再不带认证下载全部资产核对 SHA。任何 Token 不打印/不写文件/不进 APK。
9. **实车照片回归修复（roboplay01.2）**：用户提供首张极越 01 实车照片，照片中旧版 `46002` 更新中心已打开，诊断 `display-mode 6480x960`、请求 `(2160,0,6480,960)`；但系统主题将 Material Button tint 成浅色条、文字与底色接近，且单列内容铺满超宽屏字号小。只改 `JiYueUpdateActivity` UI 与新增纯色板 `RoboPalette`：Button `setBackgroundTintList(null)` 后自绘 `GradientDrawable`，显式启用/禁用颜色与字色，内容列上限1320dp居中，40sp 标题/22sp 正文/24sp 状态与按钮，三操作并排等权，新增12项 WCAG 主机断言。未改 core 模块/媒体链路/更新安全逻辑。`apktool.yml` 递增到 `46003 / 0.4.6-roboplay01.2`，重编 DEX 160,112 B，重打签名；发布同仓库新 tag，保留上一版 Release 历史。**新样式还需第二轮实车照片确认，不能以颜色断言代替视觉验收。**

## 3. 与上一版 ZkPlay-JiYue01 的迁移关系

- 上一版 `v0.4.6-jiyue01.1 / 46001` 是我们更名前的前身，`ZkPlay-JiYue01` 已改为历史/迁移仓库，其 README 指向 ROBOPlay 新主页，不再是 ROBOPlay 后续更新通道。
- 同包名、同证书：Android 允许 ROBOPlay 46002 覆盖前身。前身 v1 的更新器把更新仓库硬编码为旧 `ZkPlay-JiYue01` 且严格校验 URL；已实际在旧仓库发布**迁移镜像** Release `v0.4.6-roboplay01.1`：同一 ROBOPlay 46002 APK/清单/源码，资产 URL 位于旧仓库。v1 看到 versionCode 46002 后可下载安装；安装后的新 APK 更新源切换到新仓库 `ROBOPlay-JiYue01`，旧镜像不再更新。旧仓库迁移镜像同样完成匿名回下载哈希验证，见 `verification/legacy-mirror-verification.json`。
- 新 ROBOPlay APK **不接受**旧 ZkPlay-JiYue01 URL 作为更新源；正式后续更新只认新仓库 `ROBOPlay-JiYue01`。

## 4. 以后怎样持续发版

1. 保留本次 `roboplay-jiyue/signing/` 与原 APK 基线；后续同密钥签名。递增 `apktool.yml` versionName（如 `0.4.6-roboplay01.2`）和 versionCode（46003…，始终 > 上一版且 <2,100,000,000）。若换 ZkPlay 上游基线，先重新做哈希/锚点/标签调查，不盲打旧补丁。
2. 重建、javac/D8、签名、验证；最终 APK 名 `ROBOPlay-JiYue01-<versionName>.apk`。
3. `dist/update-manifest.json`：`schemaVersion=1`、`packageName=com.zkplay.zcar`、`versionName`、递增 `versionCode`、`apkName`、`apkSize`、小写 `apkSha256`、`sha256SumsName=SHA256SUMS.txt`；`UpdaterCore.PRODUCT/REPO` 保持 ROBOPlay 新仓库。`SHA256SUMS.txt` 至少 `<sha256>  <ROBOPlay APK>`。
4. 将 `README.md`、`adaptation/`、`tests/`、`tooling/`、`docs/`、`verification/` 与新 `dist/` 重新汇总到公开暂存目录（不要包含 signing/build/analysis/idsig/私钥）；打 `ROBOPlay-JiYue01-<versionName>-adapter-source.zip`。归档内不放自己的哈希或 SHA256SUMS 形成循环。
5. `python tooling/publish_release.py --source-root <staged> --commit-message ... --dist dist --version <versionName> --notes-file dist/release-notes.md --verification verification/public-release-download.json`。脚本只硬编码 `mengkai0930-hub/ROBOPlay-JiYue01`，不会去 DiPlay/旧 ZkPlay 仓库。仅紧急同 tag 替换资产时才加 `--replace-existing` 并说明原因。
6. 发布后检查：匿名 HTTP GET Release API `draft=false/prerelease=false`，四资产 uploaded，APK 大小/哈希/签名/versionCode 与 `SHA256SUMS.txt`、`update-manifest.json`、GitHub digest 全一致；仓库 raw README/源码/报告与 Release 一致；无签名材料泄露。
7. 车机由用户点 **ROBOPlay 极越01 更新** 检查→下载→校验→系统确认安装。ROBOPlay 不内置 GitHub Token。旧版官方 ZkPlay 因原签不同仍需用户首次备份后卸载重装；ROBOPlay 后续版本之间才可无缝覆盖。
