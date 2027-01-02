### 👋 你好，我是疏影（shuying-code）

> 疏影横斜水清浅，暗香浮动月黄昏。以代码为笔，写自己的山水。

<p>
  <a href="https://github.com/shuying-code?tab=followers"><img alt="Followers" src="https://img.shields.io/github/followers/shuying-code?label=Followers&style=flat-square&color=2f6fed"></a>
  <a href="https://github.com/shuying-code?tab=repositories"><img alt="Total Stars" src="https://img.shields.io/github/stars/shuying-code?affiliations=OWNER&style=flat-square&color=f59e0b&label=Stars"></a>
  <a href="https://github.com/shuying-code?tab=repositories"><img alt="Public Repos" src="https://img.shields.io/badge/公开项目-10%20个仓库-10b981?style=flat-square"></a>
</p>

<p>
  <img alt="Rust" src="https://img.shields.io/badge/Rust-主力语言-000000?logo=rust&logoColor=white&style=flat-square">
  <img alt="Kotlin" src="https://img.shields.io/badge/Kotlin-Android-7F52FF?logo=kotlin&logoColor=white&style=flat-square">
  <img alt="Swift" src="https://img.shields.io/badge/Swift-iOS-F05138?logo=swift&logoColor=white&style=flat-square">
  <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-Web-3178C6?logo=typescript&logoColor=white&style=flat-square">
  <img alt="Java" src="https://img.shields.io/badge/Java-Backend-ED8B00?logo=openjdk&logoColor=white&style=flat-square">
  <img alt="Go" src="https://img.shields.io/badge/Go-Backend-00ADD8?logo=go&logoColor=white&style=flat-square">
  <img alt="egui" src="https://img.shields.io/badge/GUI-egui%20%2F%20eframe-2f6fed?style=flat-square">
  <img alt="Axum" src="https://img.shields.io/badge/Web-Axum%20%2B%20SeaORM-5a3fc0?style=flat-square">
  <img alt="QUIC" src="https://img.shields.io/badge/Network-QUIC%20%2F%20Noise-0f766e?style=flat-square">
  <img alt="ONNX" src="https://img.shields.io/badge/AI-YOLOv8%20%2F%20ONNX-6d28d9?style=flat-square">
  <img alt="Docker" src="https://img.shields.io/badge/Deploy-Docker%20%2F%20GHCR-2496ED?logo=docker&logoColor=white&style=flat-square">
</p>

偏爱 **本地优先、无账号、无订阅、无遥测** 的实用工具软件；项目普遍采用 **DDD 四层架构 + 多 Crate 并行 Cargo Workspace**，配备统一的多平台 `Release Build` 自动化发布、GHCR 容器镜像与 10 语言文档。

---

## 🧭 项目全景导览（按领域分类）

| 领域 | 项目 | 定位 |
| --- | --- | --- |
| 🌐 **网络与远控** | [dynlink-rs](#-最新旗舰项目--dynlink-rs) · [aurora-desk](#-远程桌面--aurora-desk) | 动态公网 IP 零空窗无感切换引擎 · 端到端加密远程桌面 |
| 🖥️ **桌面与影音** | [wallpaper-rs](#-精选项目--wallpaper-rs) · [ysp-live](#-直播播放器--ysp-live) · [tv-guard](#-边缘-ai--tv-guard) | 五合一跨平台壁纸工作台 · 全平台电视直播 · 儿童观影距离守护 |
| 🛠️ **开发者工具** | [postman-rs](#-api-客户端--postman-rs) · [navicat-rs](#-数据库客户端--navicat-rs) | 本地化 API 客户端（CLI + GUI）· 多引擎跨平台数据库客户端 |
| 🧱 **Web 全栈** | [rwms](#-仓库管理--rwms) · [blog-rs](#-个人博客--blog-rs) | 单二进制仓库管理系统 · 双端 PWA 个人博客系统 |
| 📚 **技术知识库** | [programming-knowledge-base](#-技术知识库--programming-knowledge-base) | Java / Go / Rust 笔记、面试题、框架实战与 GC 深度对比 |

---

## 🔗 最新旗舰项目 · [dynlink-rs](https://github.com/shuying-code/dynlink-rs)

**动态公网 IP 零空窗无感切换引擎（v2.0 工程落地版）**，专为中国联通等家用动态公网宽带（IPv4/IPv6 动态重拨）、异地组网直连、NAS / SSH / 远程桌面零断流访问打造：

- 📡 **双信标加密公告牌**：主信标纯 Rust **MQTT 3.1.1 TLS** 对接 **EMQX Serverless 国内站**（`Retain=true` / `QoS=1`）；备信标 **阿里云 OSS / 腾讯云 COS / S3**（纯 Rust AWS SigV4 + 防缓存直读）；另支持 Webhook 与离线 DemoLab。
- 🔐 **纯 Rust 端到端密码学协议（零 C 依赖）**：`DLK1` 信标封包（ChaCha20-Poly1305 + AAD + Ed25519 + `SeqGuard` 防重放）与固定 **105 字节** `DLKK` 反向拍门包（防 UDP 放大反射攻击）。
- 🚇 **用户态漫游 UDP 隧道（免 TUN / 免 Root）**：X25519 + HKDF-SHA256 + 64-bit 滑动防重放窗口 + **4 MiB RingBuffer ARQ**；内置本地端口转发、**SOCKS5 代理**、**Make-Before-Break 双 Socket 平滑排空**与可选 WireGuard 适配器。
- ⚡ **毫秒级公网 IP 感知**：严格过滤 RFC1918 / CGNAT / 内网地址 + 纯 Rust **RFC 5389 UDP STUN** 探测与 NAT 行为判定 + 150ms 去抖。
- 🖥️ **多形态交互**：`dynlink` CLI + **内嵌响应式 React/TypeScript Web 控制台** + 原生跨平台 `egui` 桌面端（`dynlink-desktop`）+ **C-ABI 动态/静态库**（`dynlink-ffi` + `dynlink.h` 供 Android / iOS / Flutter 接入）。
- 🧱 **10-Crate Cargo Workspace**：`proto` / `crypto` / `detector` / `beacon` / `tunnel` / `core` / `webui` / `cli` / `desktop` / `ffi` 分层清晰，附带完整技术规范与三平台 CI。

<p align="center">
  <a href="https://github.com/shuying-code/dynlink-rs/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/shuying-code/dynlink-rs/actions/workflows/ci.yml/badge.svg"></a>
  <a href="https://github.com/shuying-code/dynlink-rs/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/shuying-code/dynlink-rs?color=blue&label=%E4%B8%8B%E8%BD%BD%E6%9C%80%E6%96%B0%E7%89%88"></a>
  <img alt="Platform" src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux%20%7C%20Docker%20%7C%20FFI-2f6fed">
  <a href="https://github.com/shuying-code/dynlink-rs/blob/main/LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-green"></a>
</p>

➡️ **[下载最新版](https://github.com/shuying-code/dynlink-rs/releases/latest)**　·　**[查看源码](https://github.com/shuying-code/dynlink-rs)**　·　**[技术规范](https://github.com/shuying-code/dynlink-rs/blob/main/docs/%E5%8A%A8%E6%80%81%E5%85%AC%E7%BD%91IP%E9%9B%B6%E7%A9%BA%E7%AA%97%E6%97%A0%E6%84%9F%E5%88%87%E6%8D%A2%E6%8A%80%E6%9C%AF%E6%96%B9%E6%A1%88.md)**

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

## 🛰️ 远程桌面 · [aurora-desk](https://github.com/shuying-code/aurora-desk)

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

## 📺 直播播放器 · [ysp-live](https://github.com/shuying-code/ysp-live)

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

## 🚸 边缘 AI · [tv-guard](https://github.com/shuying-code/tv-guard)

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

## 📮 API 客户端 · [postman-rs](https://github.com/shuying-code/postman-rs)

**本地化、无账号、无付费的 Postman 风格 API 客户端**（Windows / macOS / Linux），用 **Rust + egui/eframe** 编写，同时提供 CLI（`pmrs`）与纯 Rust 桌面 GUI（`pmrs-gui`），兼容 **Postman Collection v2.1**：

- 🧭 **双形态单二进制**：`pmrs` 命令行 + `pmrs-gui` 桌面客户端（无 WebView、8 套主题、多标签请求构建器与自动中文字体），纯本地 JSON/JSONL 工作区可直接纳入 Git。
- 🔁 **完整请求与变量体系**：支持任意 HTTP 方法、`form-data / urlencoded / raw / binary / GraphQL` 请求体、递归 `{{变量}}` 多作用域解析、动态变量与 Bearer / Basic / API Key / OAuth2 鉴权。
- 🏃 **Collection Runner 与脚本断言**：支持多迭代、CSV/JSON 数据驱动、断言统计与 CI 退出码；内置声明式断言与常见 `pm.test` / `pm.expect` 脚本解析。
- 🔌 **多协议与开发工具链**：支持 WebSocket、SSE、MQTT、GraphQL、本地 Mock 服务与性能压测；支持 Postman / OpenAPI 3 / Swagger 2 / cURL / HAR 导入、v2.1 导出及 13 种语言代码生成。
- 🧱 **8-Crate 并行 Workspace**：`pmrs-domain` / `pmrs-script` / `pmrs-infra-http` / `pmrs-infra-realtime` / `pmrs-application` / `pmrs-ui` / `pmrs-cli` / `pmrs-gui` 按 DDD 分层，**无登录 / 无订阅 / 无遥测**。

<p align="center">
  <a href="https://github.com/shuying-code/postman-rs/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/shuying-code/postman-rs?color=blue&label=%E4%B8%8B%E8%BD%BD%E6%9C%80%E6%96%B0%E7%89%88"></a>
  <a href="https://github.com/shuying-code/postman-rs/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/shuying-code/postman-rs?color=yellow"></a>
  <img alt="Platform" src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-2f6fed">
  <a href="https://github.com/shuying-code/postman-rs/blob/main/LICENSE-MIT"><img alt="License" src="https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-green"></a>
</p>

➡️ **[下载最新版](https://github.com/shuying-code/postman-rs/releases/latest)**　·　**[查看源码](https://github.com/shuying-code/postman-rs)**

---

## 🗄️ 数据库客户端 · [navicat-rs](https://github.com/shuying-code/navicat-rs)

<p align="center">
  <a href="https://github.com/shuying-code/navicat-rs">
    <img src="https://raw.githubusercontent.com/shuying-code/navicat-rs/main/assets/screenshot-welcome.png" width="76%" alt="navicat-rs — 欢迎页">
  </a>
</p>

**跨平台单文件数据库管理桌面客户端**（Windows / macOS / Linux），用 **Rust + egui/eframe** 编写，界面与工作流参考 Navicat，全部本地功能免费开放：

- 🗃️ **多引擎与对象树**：支持 SQLite（内置 `rusqlite`）与 PostgreSQL（纯 Rust 驱动）；三区多标签布局，对象树支持缩放与分组独立折叠，内嵌中文字体无 WebView。
- ⚡ **数据表与 SQL 查询**：分页浏览 / 过滤 / 内联编辑 / 排序；多语句执行、`Ctrl+Enter`、多结果网格、Explain 执行计划树、SQL 美化、大纲与查询历史。
- 📐 **设计与建模**：表结构设计器（列编辑 → DDL）、ER 图、可视化查询构建器、模型设计器（概念 / 逻辑 / 物理、反向工程、对比与同步）。
- 🔄 **数据搬运与运维**：数据传输 / 数据与结构同步、CSV / JSON / SQL / HTML 导入导出、数据泵、备份还原、监控、数据剖析、数据生成与脱敏、图表与数据字典。
- 🎨 **主题与凭据安全**：浅色 / 深色 / 午夜蓝 / 森林 / 暖沙 / 石墨 6 套主题；Windows 使用 DPAPI 加密连接密码，macOS / Linux 采用目录与文件权限隔离，配置文件原子写入。
- 🧱 **7-Crate 并行 Workspace**：`navicat-domain` / `navicat-infra-db` / `navicat-infra-storage` / `navicat-ui-kit` / `navicat-ui-workspace` / `navicat-ui-tools` / `navicat-app` 分层，**无登录 / 无订阅 / 无遥测**。

<p align="center">
  <a href="https://github.com/shuying-code/navicat-rs/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/shuying-code/navicat-rs?color=blue&label=%E4%B8%8B%E8%BD%BD%E6%9C%80%E6%96%B0%E7%89%88"></a>
  <a href="https://github.com/shuying-code/navicat-rs/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/shuying-code/navicat-rs?color=yellow"></a>
  <img alt="Platform" src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-2f6fed">
  <a href="https://github.com/shuying-code/navicat-rs/blob/main/LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-green"></a>
</p>

➡️ **[下载最新版](https://github.com/shuying-code/navicat-rs/releases/latest)**　·　**[查看源码](https://github.com/shuying-code/navicat-rs)**

---

## 📦 仓库管理 · [rwms](https://github.com/shuying-code/rwms)

**本地化、单文件、零外部数据库依赖的仓库管理系统（WMS）**，用 **Rust + Axum + SeaORM + SQLite** 构建，开箱即用：

- 🏭 **完整仓储业务**：覆盖物资 / 分类 / 仓库 / 供应商 / 客户基础资料维护，支持入库单与出库单创建（含明细）、审核（通过 / 拒绝）、库存多条件分页查询与 `/health` 探活接口。
- 🌐 **内置完整 Web UI**：自带登录、仪表盘、物资、分类、仓库、供应商、客户、入库单、出库单、库存 10 个原生 HTML/CSS/JS 前端页面，无需额外部署前端服务。
- 🔐 **JWT 认证与日志配置**：公开路由与受保护路由分离，统一 Bearer Token 认证中间件；支持 `application.yml` + 环境变量配置与 `tracing-appender` 滚动文件日志。
- 🐳 **单二进制与容器部署**：内嵌 SQLite 零中间件依赖，提供 Windows / macOS universal / Linux x64 预编译产物、Windows Inno Setup 脚本与 GHCR 容器镜像（`ghcr.io/shuying-code/rwms:latest`）。
- 🧱 **5-Crate DDD Workspace**：`rwms-domain` / `rwms-application` / `rwms-interfaces` / `rwms-infrastructure` / `rwms-server` 四层职责清晰。

<p align="center">
  <a href="https://github.com/shuying-code/rwms/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/shuying-code/rwms?color=blue&label=%E4%B8%8B%E8%BD%BD%E6%9C%80%E6%96%B0%E7%89%88"></a>
  <a href="https://github.com/shuying-code/rwms/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/shuying-code/rwms?color=yellow"></a>
  <img alt="Platform" src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux%20%7C%20Docker-2f6fed">
  <a href="https://github.com/shuying-code/rwms/blob/main/LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-green"></a>
</p>

➡️ **[下载最新版](https://github.com/shuying-code/rwms/releases/latest)**　·　**[查看源码](https://github.com/shuying-code/rwms)**

---

## 📝 个人博客 · [blog-rs](https://github.com/shuying-code/blog-rs)

**Rust 个人博客系统**，基于 **Axum 0.7 + SeaORM 0.12 + SQLite** 与 **DDD 四层架构**实现，内置 C 端博客前台与 B 端管理后台（均支持 PWA）：

- 📰 **博客前台（C 端 PWA）**：已发布文章分页列表、按 Slug 查看详情、按年月聚合归档、树形导航菜单展示、游客发表评论与已审核评论分页展示，内置 `manifest.json` 与 `sw.js` 离线缓存。
- 🛠️ **管理后台（B 端 PWA）**：站点统计仪表盘、文章增删改与状态切换（草稿 / 发布 / 归档）/ 置顶、树形导航菜单管理、评论按状态筛选与审核 / 标垃圾 / 删除、页面模板查询。
- 🔐 **认证安全与自动化初始化**：JWT + 服务端 Token 缓存 + Bcrypt 密码哈希 + 管理员角色守卫；启动时自动建表、列迁移与模板种子数据初始化。
- 🐳 **开箱即用与容器部署**：提供 `application.yml` + 环境变量覆盖、按天滚动日志、多阶段 `Dockerfile` 与 GitHub Actions CI / 多平台自动发布工作流（Windows / macOS Universal / Linux / GHCR）。

<p align="center">
  <a href="https://github.com/shuying-code/blog-rs/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/shuying-code/blog-rs/actions/workflows/ci.yml/badge.svg"></a>
  <a href="https://github.com/shuying-code/blog-rs/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/shuying-code/blog-rs?color=yellow"></a>
  <img alt="Platform" src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux%20%7C%20Docker%20%7C%20PWA-2f6fed">
  <a href="https://github.com/shuying-code/blog-rs/blob/main/LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-green"></a>
</p>

➡️ **[查看源码](https://github.com/shuying-code/blog-rs)**　·　**[Releases](https://github.com/shuying-code/blog-rs/releases)**

---

## 📚 技术知识库 · [programming-knowledge-base](https://github.com/shuying-code/programming-knowledge-base)

**面向后端开发的个人编程知识库**，围绕 **Java / Go / Rust** 三大方向系统整理，全部文档同步提供 Markdown（在线阅读）与 `.docx`（下载编辑）：

- ☕ **Java（`01_Java`）**：14 章知识笔记合集（集合 / JVM / 并发 / Spring / MySQL / Redis / Netty / 分布式等）+ 12 章高频面试题（精编版）+ 21 张百度脑图合并为 3 册大纲与单个 `.km` 思维导图合集。
- 🐹 **Go（`02_Go`）**：17 章知识笔记合集（GMP 调度 / 逃逸分析 / 内存分配与碎片治理 / GC 底层原理等）+ 56 道高频问答与 7 道代码题 + 常用框架与实战指南（Gin / Echo / GORM / go-zero）。
- 🦀 **Rust（`03_Rust`）**：18 章知识笔记合集（所有权 / 生命周期 / 异步 / 无 GC 内存碎片治理等）+ 62 道高频问答与 7 道代码题 + 常用框架与实战指南 + 可运行示例项目 `axum-todo-api`（Axum 0.8 + Tokio）。
- ⚖️ **三语言深度横向对比**：覆盖语言特性、并发模型、垃圾回收与内存碎片治理演进（JDK 6→25+ / Go 1.0→1.25+ / Rust 1.0→Edition 2024+）以及工程选型建议。
- 🗂️ **完整索引与多语言入口**：配套用户操作手册、知识库索引、逐文件全量清单 CSV、44 本经典书籍清单以及 10 种语言 README。

<p align="center">
  <a href="https://github.com/shuying-code/programming-knowledge-base/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/shuying-code/programming-knowledge-base?color=blue&label=%E5%BD%92%E6%A1%A3%E7%89%88%E6%9C%AC"></a>
  <a href="https://github.com/shuying-code/programming-knowledge-base/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/shuying-code/programming-knowledge-base?color=yellow"></a>
  <img alt="Stack" src="https://img.shields.io/badge/stack-Java%20%7C%20Go%20%7C%20Rust-2f6fed">
  <a href="https://github.com/shuying-code/programming-knowledge-base/blob/main/LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-green"></a>
</p>

➡️ **[在线阅读](https://github.com/shuying-code/programming-knowledge-base)**　·　**[用户操作手册](https://github.com/shuying-code/programming-knowledge-base/blob/main/00_%E7%B4%A2%E5%BC%95/%E7%94%A8%E6%88%B7%E6%93%8D%E4%BD%9C%E6%89%8B%E5%86%8C.md)**　·　**[归档下载](https://github.com/shuying-code/programming-knowledge-base/releases/latest)**

---

## 🏗️ 工程架构与统一规范

- **架构分层**：坚持 **DDD 四层架构**（`domain` / `application` / `infrastructure` / `interfaces`）与 **多 Crate 并行 Cargo Workspace**，边界清晰、职责内聚。
- **本地优先**：无登录、无订阅、无遥测，敏感凭据优先使用系统安全存储（如 Windows DPAPI）或端到端加密（Noise / ChaCha20-Poly1305）。
- **自动化交付**：统一使用 GitHub Actions `Release Build` 产出 Windows / macOS / Linux 多平台包、`SHA256SUMS.txt` 与 GHCR 容器镜像。
- **国际化与社区规范**：主流项目统一配备 **10 种语言 README**、MIT 开源协议、`CONTRIBUTING.md`、`SECURITY.md`、Issue / PR 模板与 `.editorconfig`。

---

## 🚀 全部公开项目一览

| 项目 | 类型 | 简介 | 技术栈 | 协议 |
| --- | --- | --- | --- | --- |
| [dynlink-rs](https://github.com/shuying-code/dynlink-rs) | 网络隧道 | 动态公网 IP 零空窗无感切换引擎（双信标 + ARQ 漫游隧道 + Web/桌面/FFI） | Rust · Axum · React · egui · MQTT | MIT |
| [wallpaper-rs](https://github.com/shuying-code/wallpaper-rs) | 桌面 / 移动 | 壁纸 · 音乐 · 视频 · 硬件 · 人脸识别五合一工作台 | Rust · egui · mpv · ONNX | MIT |
| [aurora-desk](https://github.com/shuying-code/aurora-desk) | 远程桌面 | Noise 端到端加密远控，P2P 直连优先、自动回退中继，含 WASM 控制端 | Rust · Axum · QUIC · WASM · wgpu | Non-Commercial (planned) |
| [ysp-live](https://github.com/shuying-code/ysp-live) | 直播播放器 | Android TV / 手机 / iOS / Windows 直播客户端，官方鉴权 + 原生播放 | Rust · Kotlin · Swift · libmpv | MIT |
| [tv-guard](https://github.com/shuying-code/tv-guard) | 边缘 AI | 儿童电视距离守护：人体检测 + 近区判定 + 语音提醒 + 电视暂停/遮挡 | Rust · YOLOv8n · ONNX | MIT |
| [postman-rs](https://github.com/shuying-code/postman-rs) | 开发工具 | 本地化 API 客户端：CLI（`pmrs`）+ GUI（`pmrs-gui`），兼容 Collection v2.1 | Rust · egui · 8-Crate | MIT / Apache-2.0 |
| [navicat-rs](https://github.com/shuying-code/navicat-rs) | 开发工具 | 跨平台数据库管理客户端：多引擎、ER 图 / 查询构建器、6 套主题 | Rust · egui · 7-Crate | MIT |
| [rwms](https://github.com/shuying-code/rwms) | Web 后端 | 仓库管理系统：基础资料 / 出入库 / 库存，内置 Web UI 与 JWT，单二进制 | Rust · Axum · SeaORM · SQLite | MIT |
| [blog-rs](https://github.com/shuying-code/blog-rs) | Web 后端 | 个人博客系统：DDD 四层架构，C 端前台 + B 端后台（双端 PWA） | Rust · Axum · SeaORM · SQLite · Docker | MIT |
| [programming-knowledge-base](https://github.com/shuying-code/programming-knowledge-base) | 知识库 | Java / Go / Rust 笔记、面试题、框架实战与 GC 深度对比（10 语言 README） | Markdown · docx · Axum 示例 | MIT |

---

## 📫 交流与反馈

- Bug 反馈与功能建议请直接前往对应仓库的 **Issues** 页面提交（提交前请先脱敏密钥、密码与真实 IP）。
- 安全漏洞请使用对应仓库的 **Security Advisory** 私密通道报告。
- 如果这些开源工具对你有帮助，欢迎点一个 ⭐ Star 支持！

<sub>🦀 Rust · 🤖 Kotlin · 🍎 Swift · 跨平台 · 本地优先 · 无遥测</sub>