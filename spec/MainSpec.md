# Technology Stack

## 文件目的

本文件用於定義「台灣兒童資訊教育協會」的技術棧與技術決策原則。
所有系統設計、功能開發、AI 協作產出，皆必須遵循本文件所定義之技術範圍與限制。

---

## AI 協作規範（AI Usage Rules）

- 每次用戶提出需求後，請先確認後再執行程式設計
- AI 產生之程式碼必須符合本技術棧規格
- AI 不得引入未授權的套件、框架或架構
- 若需偏離本文件規範，必須明確標註與說明原因
- 若發現更適合或是不清楚的方式，請先跟我討論在執行
- 可以使用現有的套件做使用，不必重造輪子，但使用套件前需要跟用戶確認。
- 建立一個資料夾，在每完成一個功能，請記錄在裡面，並根據以下格式建立.md，[功能-版本.md]，範例：設計首頁-001.md

## 系統架構總覽

- 架構模式：單體式 Web Application
- 以後端為主導的伺服器端渲染（SSR）
- 清楚分離：
  - 表現層（Templates / Frontend）
  - 商業邏輯層（Backend Services）
  - 資料存取層（ORM / Database）

---

## 前端技術棧（Frontend Stack）

### 使用技術

- HTML5
- Bootstrap 4 CSS
- JavaScript

### 使用規範

- 所有樣式以 Bootstrap utility classes 為主
- 版型設計需遵循 Mobile First 原則
- 設計遵守 /Users/huangjunming/Desktop/CodePro系統開發/CodeProAssociationWeb/.agent/SKILL.md 的 fontend design
- JavaScript 僅用於必要的互動增強（Progressive Enhancement）

### UI 規範

- 使用活潑鮮豔的顏色符合國小學生喜愛的風格，線條與簡潔的字卡
- 圖片、區塊使用圓角
- 每頁Hero圖佔滿整個視窗，簡潔有力的大標題
- 文字簡潔舒適，搭配ICON
- Nav設計成下拉展開
- 適時地使用css animation，使操作者能夠更舒適的使用網站
- 每個section可以加入不規則柔和的幾何圖形與線條當作背景

### 限制事項

- 不使用 SPA 框架（React / Vue / Angular）
- 不引入額外 CSS Framework
- 不實作前端狀態管理架構

---

## 後端技術棧（Backend Stack）

### 使用技術

- Python
- Django 5.2.11 (LTS)

### 使用規範

- 必須遵循 Django MVT 架構
- 商業邏輯需集中於：
  - Model methods
  - Service layer（若有）
- View 僅負責請求處理與回傳結果

### 限制事項

- 不引入其他後端框架
- API 僅供內部使用，除非另有 API 規格文件定義

---

## 資料庫技術棧（Database Stack）

### 使用技術

- MySQL

### 使用規範

- 所有資料結構變更必須透過 Django migrations 管理
- 優先使用 ORM，避免直接撰寫 raw SQL

---

## 內容管理（Content Management）

### 使用技術

- Django Admin（客製化 CMS）

### 使用規範

- 僅限內部人員使用
- 所有前台顯示內容必須由 CMS 管控
- 不允許前台直接編輯資料

---

## 基礎設施與部署（Infrastructure & Deployment）

### 使用技術

- Docker

### 使用規範

- 開發、測試、正式環境需可由 Docker 重現

---

## 資安與合規（Security & Compliance）

- 全站必須使用 HTTPS
- 啟用 Django CSRF 防護機制
- 公開表單需具備基本防濫用機制
- 前台不得顯示任何個人敏感資料

---

## 開發流程規範（Development Guidelines）

- 版本控制：Git
- 分支策略：Git Flow 或 Trunk-based（專案決定）
- Commit 規範：Conventional Commits
- 所有程式碼需可被他人維護

---

## 變更管理（Change Management）

- 技術棧變更需經過技術評估與審查
- 所有變更需記錄變更日期與理由

## 協會相關資訊

- 協會名稱：台灣兒童資訊教育協會
- 協會介紹
- 協會宗旨
- 協會願景
- 協會使命
- 協會核心價值
- 協會組織架構
- 協會聯絡資訊
- 協會立案資訊

## 檔案結構

CodeProAssociationWeb/
├── core/                       # Django 專案核心配置
│   ├── settings.py             # 資料庫 (MySQL) 與靜態檔案配置
│   ├── urls.py                 # 總路由
│   └── wsgi.py
├── apps/                       # 業務邏輯應用程式
│   └── website/                # 協會入口網站 App
│       ├── models.py           # 儲存協會資訊、宗旨、組織架構等
│       ├── views.py            # 處理頁面請求
│       ├── services.py         # 封裝複雜商業邏輯 (Service Layer)
│       ├── admin.py            # 客製化 Django Admin (CMS)
│       ├── urls.py
│       └── migrations/
├── static/                     # 靜態資源
│   ├── css/
│   │   ├── bootstrap.min.css   # Bootstrap 4 核心
│   │   ├── animations.css      # 自定義 CSS 動畫
│   │   └── main.css            # 核心樣式 (圓角、幾何背景、配色)
│   ├── js/
│   │   └── main.js             # 導覽列下拉、互動增強
│   └── img/                    # 協會 Logo、Hero 背景圖、Icons
├── templates/                  # Django Templates (MVT)
│   ├── base.html               # 基礎佈局 (含 Nav, Footer)
│   ├── partials/
│   │   ├── _navbar.html        # 下拉式導覽列
│   │   ├──_footer.html
│   │   └── _shapes.html        # 不規則幾何圖形組件
│   └── website/
│       ├── index.html          # 首頁 (Hero Section)
│       ├── about.html          # 協會介紹/宗旨/願景
│       └── contact.html        # 聯絡資訊
├── docker/                     # 容器化配置
│   ├── Dockerfile
│   └── docker-compose.yml
├── manage.py
└── requirements.txt            # Django 5.2.11, mysqlclient 等

## 套件使用

- icon
  - <https://fonts.google.com/icons>

- 輪播套件
  - <https://owlcarousel2.github.io/OwlCarousel2/>

- 隨機產生圖片
  - <https://picsum.photos/>

- 字體

  ```
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Chiron+GoRound+TC:wght@200..900&display=swap" rel="stylesheet">

  .chiron-goround-tc-<uniquifier> {
    font-family: "Chiron GoRound TC", sans-serif;
    font-optical-sizing: auto;
    font-weight: <weight>;
    font-style: normal;
  }
  ```

## 主要網頁架構

- 一、首頁
  - 我們是誰？
    - 願景
    - 使命
    - 服務項目：師資培訓 / 大獅盃

- 二、師資培訓
  - 教師專區banner（按鈕：培訓報名｜證書查詢）
  - 師培介紹+師資理念（影片）
  - 師訓流程（簡易-由睿智教育做訓練）
  - 師培通過名單 ＋ 證書查詢
  - 個別優良師資影片/文章
  - 最新活動（教學研討會）
  - 立即加入師培計劃，成為CodePro團隊一員
- 三、大獅盃
  - banner→立即報名
  - 大獅盃比賽花絮影片
  - 大獅盃介紹
  - 參賽對象
  - 報名時程
  - 參賽組別
  - 賽前衝刺工作坊
  - 報名費用
  - 參賽時程
  - 評分標準與獎項
  - 填表報名
