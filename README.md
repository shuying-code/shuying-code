### 👋 你好，我是 shuying-code

> 疏影横斜水清浅，暗香浮动月黄昏。以代码为笔，写自己的山水。

<p>
  <img alt="Rust" src="https://img.shields.io/badge/Rust-主力语言-000000?logo=rust&logoColor=white">
  <img alt="Kotlin" src="https://img.shields.io/badge/Kotlin-Android-7F52FF?logo=kotlin&logoColor=white">
  <img alt="Swift" src="https://img.shields.io/badge/Swift-iOS-F05138?logo=swift&logoColor=white">
  <img alt="egui" src="https://img.shields.io/badge/GUI-egui%20%2F%20eframe-2f6fed">
  <img alt="Axum" src="https://img.shields.io/badge/Web-Axum%20%2B%20SeaORM-5a3fc0">
</p>

偏爱 **本地优先、无账号、无订阅、无遥测** 的工具软件；项目多采用 **DDD 分层 + 多 Crate 并行 Cargo Workspace**，并由统一的 `Release Build` 工作流自动打包多平台产物。

---

## 🖼️ 精选项目 · [wallpaper-rs](https://github.com/shuying-code/wallpaper-rs)

<p align="center">
  <a href="https://github.com/shuying-code/wallpaper-rs">
    <img src="https://raw.githubusercontent.com/shuying-code/wallpaper-rs/main/assets/screenshot-online.png?v=0.15.4" width="72%" alt="wallpaper-rs — 网上壁纸库">
  </a>
</p>

**跨平台壁纸与多域工作台**（Windows / macOS / Linux / Android，iOS 提供未签名 IPA），用 **Rust + egui/eframe** 编写，**壁纸 / 音乐 / 视频 / 硬件 / 人脸识别** 五个一级菜单，默认进入「网上壁纸库」：

- 🌐 **网上壁纸库**：聚合必应每日 4K · 彼岸图网（静态）与 MoeWalls · MotionBGs（动态），一次搜索全部站点；下载原图 / 动态壁纸 MP4，一键设为桌面 / 锁屏 / 动态壁纸。
- 🎞 **动态壁纸**：Windows / macOS / Linux-X11 在桌面图标层之下自建宿主 + mpv 循环播放；Android 走系统 `VideoWallpaperService`；休眠唤醒后自动重建，轮播可混入视频。
- 🎵 **音乐 / 视频 / 电视直播**：本地媒体库 + 聚合免费在线音乐库；Windows 提供 51 路免费央视 / 卫视直播（WebView2 官方鉴权 + mpv 原生播放，悬浮频道面板与今日节目单）。
- 🎛 **硬件域（Windows）**：华硕 Aura COM 分设备灯效控制、Fan Xpert 只读；私有 HID 协议直连 ATK YOGO75 PRO 键盘与达尔优 EM915 鼠标（灯效 / 改键 / 宏 / DPI / 回报率）。
- 👤 **本地人脸识别智能感知**：YuNet 检测 + SFace / ArcFace 双模型多帧融合，Windows 优先 DirectML GPU、回退纯 Rust `tract-onnx`；陌生人或离开自动锁屏，特征只存本机，无摄像头时不启用。
- 🧱 **多 Crate Workspace**：`wp-domain` / `wp-ui-kit` / `wp-infra-platform` / `wp-engine-*` / `wp-ui-pages` / `wallpaper-app` / `wallpaper-android` 分层；mpv 按需下载不内置，**无登录 / 无订阅 / 无遥测**。

<p align="center">
  <a href="https://github.com/shuying-code/wallpaper-rs/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/shuying-code/wallpaper-rs?color=blue&label=%E4%B8%8B%E8%BD%BD%E6%9C%80%E6%96%B0%E7%89%88"></a>
  <a href="https://github.com/shuying-code/wallpaper-rs/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/shuying-code/wallpaper-rs?color=yellow"></a>
  <img alt="Platform" src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux%20%7C%20Android%20%7C%20iOS-2f6fed">
  <a href="https://github.com/shuying-code/wallpaper-rs/blob/main/LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-green"></a>
</p>

➡️ **[下载最新版](https://github.com/shuying-code/wallpaper-rs/releases/latest)**　·　**[查看源码](https://github.com/shuying-code/wallpaper-rs)**

---

## 🛰️ 新项目 · [aurora-desk](https://github.com/shuying-code/aurora-desk)

**端到端加密远程桌面**，用 **Rust** 编写，单个桌面应用提供「连接远程 / 允许被控 / 设置 / 帮助」四个入口，服务端为单二进制 `aurora-server`：

- 🔐 **零信任中继**：`Noise_XXpsk3_25519_ChaChaPoly_BLAKE2s` 握手，PSK 由独立密码 + 会话码经 Argon2id 派生；中继只转发密文，不持有密码与密钥。
- 🚀 **P2P 直连优先**：内置 UDP rendezvous / STUN 打洞，成功后经 QUIC（Quinn）+ Noise 传输屏幕帧，失败或 5 秒无数据自动回退 WebSocket 中继。
- 🖥 **低延迟画面管线**：Windows WGC 持续抓屏 + 64×64 瓦片脏矩形局部更新 + 单帧在途背压，静止画面零视频流量；`wgpu` DX12 渲染，可选 FFmpeg H.264。
- 🌍 **多端接入**：桌面客户端（托盘 / 自启 / 本机浏览器工作台）、同源 `/app` WASM 浏览器控制端、`/admin` 管理员控制台、Android 控制端动态库；支持 1 控制 + 3 观看席位。
- 📋 **会话能力**：文本 / 图片剪贴板双向同步、加密文件传输（SHA-256 校验）、本地录屏、密码失败在线锁定、断线重连。
- 🧱 **11-Member Cargo Workspace**：`aurora-proto`（零 tokio、WASM 兼容）/ `aurora-p2p` / `aurora-video` / `aurora-host` / `aurora-viewer` / `aurora-ui` 等边界清晰。

<p align="center">
  <a href="https://github.com/shuying-code/aurora-desk/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/shuying-code/aurora-desk?color=blue&label=%E4%B8%8B%E8%BD%BD%E6%9C%80%E6%96%B0%E7%89%88"></a>
  <a href="https://github.com/shuying-code/aurora-desk/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/shuying-code/aurora-desk?color=yellow"></a>
  <img alt="Platform" src="https://img.shields.io/badge/platform-Windows%20%7C%20Web%20PWA%20%7C%20Android-2f6fed">
</p>

➡️ **[下载最新版](https://github.com/shuying-code/aurora-desk/releases/latest)**　·　**[查看源码](https://github.com/shuying-code/aurora-desk)**

> 非生产版：实机验证目前仅在 Windows 完成，macOS / Linux 仅保留代码路径、尚未验收。

---

## 📺 [ysp-live](https://github.com/shuying-code/ysp-live)

<p align="center">
  <a href="https://github.com/shuying-code/ysp-live">
    <img src="https://raw.githubusercontent.com/shuying-code/ysp-live/main/ios/YspLive/Assets.xcassets/AppIcon.appiconset/AppIcon-1024.png" width="120" alt="YSP Live">
  </a>
</p>

**Android TV / Android 手机 / iPhone · iPad / Windows 直播客户端**，用 **Rust + Kotlin + Swift** 分层实现：

- 🔐 **隐藏 WebView 官方鉴权**：不伪造签名，让官方页面自己完成 `token` / `ysign` 等易变逻辑。
- ▶️ **原生播放 + 官方回退**：Android 使用 libmpv，iOS 使用 AVPlayer，Windows 复用 mpv（IPC）；已验证频道走原生，其余保留官方页内播放器。
- 📺 **电视与手机双体验**：D-pad 频道抽屉、当天 EPG、连续切台、后台播放；Android 提供可选 Kiosk 变体。
- 🧩 **多语言各司其职**：`ysp-core` 负责共享校验核心，`ysp-android-jni` 桥接 Kotlin，`ysp-desktop*` 负责 Windows 端，JavaScript 只做官方页面内桥接。

<p align="center">
  <a href="https://github.com/shuying-code/ysp-live/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/shuying-code/ysp-live?color=blue&label=%E4%B8%8B%E8%BD%BD%E6%9C%80%E6%96%B0%E7%89%88"></a>
  <a href="https://github.com/shuying-code/ysp-live/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/shuying-code/ysp-live?color=yellow"></a>
  <img alt="Android" src="https://img.shields.io/badge/Android-6.0%2B-3DDC84?logo=android&logoColor=white">
  <img alt="iOS" src="https://img.shields.io/badge/iOS-17.0%2B-000000?logo=apple&logoColor=white">
  <a href="https://github.com/shuying-code/ysp-live/blob/main/LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-green"></a>
</p>

➡️ **[下载最新版](https://github.com/shuying-code/ysp-live/releases/latest)**　·　**[查看源码](https://github.com/shuying-code/ysp-live)**　·　**[语言与模块选型](https://github.com/shuying-code/ysp-live/blob/main/docs/LANGUAGE_AND_MODULES.md)**

> 仅用于播放器技术验证，不提供内容授权；不支持 DRM / 付费 / 地区限制绕过。

---

## 🚸 [tv-guard](https://github.com/shuying-code/tv-guard)

<p align="center">
  <a href="https://github.com/shuying-code/tv-guard">
    <img src="https://raw.githubusercontent.com/shuying-code/tv-guard/main/assets/screenshot-dashboard.png" width="82%" alt="TV Guard 本地控制台">
  </a>
</p>

**本地优先的儿童电视距离守护系统**，用 **Rust + YOLOv8n ONNX** 实现：

- 🧍 **全人体检测**：不依赖人脸，背对/侧对镜头也能识别进入电视近区的孩子。
- 📏 **近区多边形 + 脚点判定**：在控制台画面上点选 4–8 个点，按站位判定安全距离。
- 🔊 **分级语音提醒**：先提醒，宽限期后仍不离开才暂停电视；离开后自动恢复。
- 📺 **电视/盒子联动**：Android TV/盒子 ADB、Roku、HTTP Webhook、HDMI-CEC 命令模板；支持主页/黑屏/图片遮挡。
- 🖥 **本地 Web 控制台**：默认仅监听 `127.0.0.1:47831`，实时预览、近区标定、状态机、事件流与一键测试。
- 🪟 **Windows 后台运行**：登录隐藏启动（已实测）、Windows 服务（已实现，未独立验收）、单实例互斥与崩溃恢复；macOS/Linux 提供 RTSP/Mock 构建。

<p align="center">
  <a href="https://github.com/shuying-code/tv-guard/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/shuying-code/tv-guard?color=blue&label=%E4%B8%8B%E8%BD%BD%E6%9C%80%E6%96%B0%E7%89%88"></a>
  <a href="https://github.com/shuying-code/tv-guard/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/shuying-code/tv-guard?color=yellow"></a>
  <img alt="Platform" src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-2f6fed">
  <a href="https://github.com/shuying-code/tv-guard/blob/main/LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-green"></a>
</p>

➡️ **[下载最新版](https://github.com/shuying-code/tv-guard/releases/latest)**　·　**[查看源码](https://github.com/shuying-code/tv-guard)**

---

## 🚀 全部公开项目

| 项目 | 类型 | 简介 | 技术栈 |
| --- | --- | --- | --- |
| [wallpaper-rs](https://github.com/shuying-code/wallpaper-rs) | 桌面 / 移动 | 壁纸 · 音乐 · 视频 · 硬件 · 人脸识别五合一工作台 | Rust · egui · mpv · ONNX |
| [aurora-desk](https://github.com/shuying-code/aurora-desk) | 远程桌面 | Noise 端到端加密远控，P2P 直连优先、自动回退中继，含浏览器 WASM 控制端 | Rust · Axum · QUIC · WASM · wgpu |
| [ysp-live](https://github.com/shuying-code/ysp-live) | 直播播放器 | Android TV / 手机 / iOS / Windows 直播客户端，官方鉴权 + 原生播放 | Rust · Kotlin · Swift · libmpv |
| [tv-guard](https://github.com/shuying-code/tv-guard) | 边缘 AI | 儿童电视距离守护：人体检测 + 近区判定 + 语音提醒 + 电视暂停/遮挡 | Rust · YOLOv8n · ONNX |
| [postman-rs](https://github.com/shuying-code/postman-rs) | 开发工具 | 本地化 Postman 风格 API 客户端：CLI（`pmrs`）+ GUI（`pmrs-gui`），兼容 Collection v2.1，支持脚本测试、WebSocket / SSE / MQTT | Rust · egui · 8-Crate |
| [navicat-rs](https://github.com/shuying-code/navicat-rs) | 开发工具 | 跨平台数据库管理客户端：多引擎、查询 / 表设计器 / ER 图 / 查询构建器、6 套主题，全部功能免费 | Rust · egui · 7-Crate |
| [rwms](https://github.com/shuying-code/rwms) | Web 后端 | 仓库管理系统：物资 / 仓库 / 供应商 / 客户 / 出入库 / 库存，内置 Web 前端与 JWT 认证，单二进制 | Rust · Axum · SeaORM · SQLite |
| [blog-rs](https://github.com/shuying-code/blog-rs) | Web 后端 | 个人博客系统：DDD 四层架构，C 端博客前台 + B 端管理后台（均为 PWA），文章 / 菜单 / 评论审核 / 仪表盘 | Rust · Axum · SeaORM · SQLite · JWT |
| [programming-knowledge-base](https://github.com/shuying-code/programming-knowledge-base) | 知识库 | Java / Go / Rust 知识笔记、面试题、框架实战与 GC / 内存碎片治理横向对比（10 语言 README） | Markdown · Axum 示例 |

---

<sub>🦀 Rust · 🤖 Kotlin · 🍎 Swift · 跨平台 · 本地优先 · 无遥测</sub>
