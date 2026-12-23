# ROBOPlay 极越01 0.4.6-roboplay01.1

项目正式由 **ZkPlay 极越适配** 更名为 **ROBOPlay**。本版是更名后的首个独立构建，继续基于用户提供的 ZkPlay 0.4.6（上游包名 `com.zkplay.zcar`、versionCode 1307、SHA-256 `9ae9f79e…bd0db4`）做本地适配，不混用 DiPlay 或其它同名项目。

## 更名内容

- 桌面应用名与所有语言可见文案改为 **ROBOPlay**；适配层源码、线程/缓存/日志、更新器、provider、产物及新仓库统一新命名空间；原 ZkPlay/xcertplay/DiAuto 上游署名保留并明确写成独立适配。
- Android 包名仍 `com.zkplay.zcar`，versionName `0.4.6-roboplay01.1`，versionCode `46002`；沿用前版独立签名密钥，已安装前版 `46001` 可由同签 46002 覆盖升级。
- 上游 `X-ZkPlay-*` 后端协议头、类名、模块 ID、小写存储键保持以兼容原有扩展/数据；这些内部技术身份不是界面品牌。

## 保留功能

- **第 2、3 屏**：6480×960 请求 x=2160..6480，4320 逻辑画布填满，2160/2032/2183 单窗安全回退；不改音视频解码/音频输出主链路，不强制全屏/隐藏原车栏。
- **Simo Companion SDK 1.2.1 Adapter-only**：`PROTOCOL=1`、`CAPABILITIES=0`；不声明播放/歌词/外观/诊断/生命周期/全屏，不注册媒体会话、不抢音频焦点。
- **手动更新中心**：独立图标“ROBOPlay 极越01 更新”；仅点击才检查/下载/安装；公开源仅 `mengkai0930-hub/ROBOPlay-JiYue01`；双重 SHA-256、包名/签名证书/versionCode 预检后交 Android 系统安装器。无 GitHub 登录/Token 输入，原版旧更新源停用。前一版 ZkPlay-JiYue01 仅历史迁移镜像，不是 ROBOPlay 长期更新源。

## 校验与未验证

- 主机纯逻辑 24/24 通过；apktool 重建、D8、`apksigner` v2/v3、`aapt`/`apkanalyzer`、嵌套 DEX/bundle 哈希、公开匿名回下载均通过（以 Release 的 `SHA256SUMS.txt`、`update-manifest.json` 和仓库验证 JSON 为准）。
- **未实车/未 iPhone 验证**：不宣称已比 DiPlay 明显更快、OEM 一定接受两屏、Dock/SR 一定无遮挡、小宇宙实车可发现或车机内更新闭环已跑通。无 emulator/Robolectric/完整上游测试套；ZkPlay 完整公开源码未找到，本附件只是 ROBOPlay 适配层源码、补丁与构建/测试文档，不是上游完整源码。
