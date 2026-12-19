# tools — 開發記錄
^ck-a77d40-0 ^ck-58c0cc-0

## 2026-03-17（一）
^ck-1acc91-1 ^ck-3097b0-1

### 12:00 [NB] 初始建立 + espanso-projects 工具

- 建立 tools repo，定義 8 條建新工具的規則(README.md)
- 完成第一個工具 espanso(專案名稱快速輸入)
- 在 env.machines.md 記錄 Espanso 安裝，DT 待辦也記了 ^ck-c3b5b3-2

### 12:50 [NB] 定義新工具流程 + 基礎建設

- 討論新開工具的標準流程：先討論(痛點 → 方案比較 → 選定) → 再建置 → commit
- 建立 tools/CLAUDE.md：環境需求、新工具三階段流程、env.machines.md 更新時機
- 建立 tools/ROADMAP.md：用 Incubator 區放未成熟的想法，成熟後移入階段目標
- 建立 tools/log_chronological.md：tools 根目錄的開發記錄
- env.machines.md 更新規則：有新外部依賴才記，純用既有環境不用動 ^ck-48965d-3

### 13:23 [NB] espanso 大幅升級：後綴觸發 + 雙輸入法同步

- espanso-projects 改名為 espanso
- trigger 從前綴 `;esp` 改為後綴 `esp;`（跟無蝦米打法一致）
- 經多輪迭代：縮寫+多長度 → 最短2字母 → 最終簡化為一律前4字母（短key會干擾無蝦米）
- gen_espanso.py 同時寫入 Espanso yml 和無蝦米 liu.box，兩個輸入法模式都能快速輸入專案名
- 撞名規則：各管各的（無蝦米保留手動中文條目，Espanso 全部生成）
- liu.box 備份進 repo，與 Dropbox 雙向同步 ^ck-58b70f-4

### 13:31 [NB] liu-updater：時間字根自動更新

- 痛點：liu.box 裡的時間字根（年度、月份、季度）以前手動更新，放了四年沒改
- 建立 liu-updater 工具，一鍵更新所有時間字根
- 年度字根：LLY/LY/TY/NY/NNY（前年～後年）、TM（這個月）
- 季度字根：EQ/RQ/SQ/FQ（嘸蝦米數字 E=1 R=2 S=3 F=4）、ERQ（上半年）、ESQ（前三季累計）、QARP（年報）
- 臨近2季度原則：當季±1季年份明確，距離2季時 1Q↔3Q 明確、2Q↔4Q 模糊不帶年
- 一次性清理：刪掉過時的 `TD; TD-SCDMA` 條目 ^ck-7f41b0-5

## 2026-03-18（三）
^ck-8754a3-6 ^ck-b4858a-6

### 12:00 [NB] liu-updater 季度更新

- 手動跑 liu-updater，更新 liu.box 時間字根 ^ck-97b8b6-7

### 13:46 [NB] wifi-keepalive 開案：iPhone 熱點斷線自動重連

- 痛點：iPhone 個人熱點連 NB，30-60 分鐘自動斷線（iOS 省電機制已知問題）
- 方案討論：PowerShell vs Python → 選 PowerShell（零依賴、系統指令原生、不跨平台）
- 建立 wifi-keepalive 工具：keep-alive ping + 斷線自動重連 + CSV log
- 支援多 SSID（兩支 iPhone），斷線時優先重連最近用過的
- 設定直接寫腳本頂部變數（最簡單），log 用 CSV（最精簡）
- 實測發現問題：netsh 輸出 Unicode 右單引號（U+2019）被轉成 `?`，SSID 比對失敗
- 嘗試 Get-NetConnectionProfile 可保留 Unicode，待下次 session 繼續修正
- 建立 wifi-keepalive/ROADMAP.md：三階段（核心功能 → 穩定運行 → 觀察分析） ^ck-0e1982-8

## 2026-03-20（五）
^ck-7aedfb-9 ^ck-c9bb9a-9

### 21:58 [DESKTOP] espanso：liu.box 升為 single source of truth

- liu.box 手動區現在是 Espanso 和嘸蝦米的共用字串來源
- gen_espanso.py 讀 liu.box 手動條目 → 同時寫入 Espanso config 和 liu.box 自動區
- 以後只要改 liu.box 手動區，跑一次 gen_espanso.py 兩邊都更新
- 579 筆手動條目 + 24 筆專案 trigger，0 衝突 ^ck-7d9e0c-10

## 2026-03-21（六）
^ck-241edf-11 ^ck-426794-11

### 15:22 [DESKTOP] Dropbox 路徑改環境變數 + 首筆共用字串測試

- DESKTOP 的 Dropbox 在 D:\Dropbox，NB 在 %USERPROFILE%\Dropbox，寫死路徑會壞
- gen_espanso.py 改用 DROPBOX_PATH 環境變數，沒設時 fallback 讀 repo 備份
- DESKTOP 已設 `setx DROPBOX_PATH "D:\Dropbox"`，NB 待設
- 首筆共用字串測試：加入 OBS; Obsidian，確認嘸蝦米和 Espanso 兩邊都生效 ^ck-d2f0cf-12

## 2026-03-25（二）
^ck-fdcf62-13 ^ck-259d30-13

### 05:50 [DESKTOP] espanso 與嘸蝦米分工：各管各的

- 發現 espanso 和嘸蝦米同時監聽鍵盤會打架：短 key（如 `i;`）搶先觸發、`word: true` 會吃字
- 嘗試過 `word: true`（吃字）、IME 偵測自動切換（防毒擋 C# interop）、最低長度門檻（workaround）
- 最終決策：espanso 只管專案 trigger，手動條目留給嘸蝦米，兩邊不重疊
- 關閉 espanso 的 Alt+Space 搜尋快捷鍵（default.yml 加 `search_shortcut: "off"`） ^ck-cb83dc-14

### 22:38 [DESKTOP] 停用 espanso，trigger 全部交給嘸蝦米

- espanso 和嘸蝦米兩套 low-level keyboard hook 並存，疑似造成系統不穩（視窗高速閃爍、無法操作、只能重開機）
- 問題在裝 espanso 之後才出現，重開機後仍會復發（espanso 有開機自啟）
- 決策：停用 espanso，所有 trigger 統一由嘸蝦米 liu.box 處理（ZZAUTO 區已有 26 個專案 trigger）
- 做了什麼：
  - 停止 espanso 服務
  - 刪除 Startup 資料夾的 espanso.lnk（不再開機自啟）
  - gen_espanso.py 移除 espanso 產出邏輯（generate_espanso()、import yaml、ESPANSO_MATCH），只更新 liu.box ^ck-a21b87-15

## 2026-04-18（六）
^ck-628110-16 ^ck-3260c6-16

### 19:15 [MAC-MINI] pinyin-drill v0.1.0 開案（階段目標 D）

**痛點**：Mac 原生拼音日常可用，但兩類場景卡：
1. 簡拼遇第二字裸母音（方案 fang-an）要用 apostrophe `f'an`，否則 `fa` 被解成單音節
2. n/ng 前後鼻音（台灣口音盲點），生/深、京/金常誤判

**設計決策**：
- 純英文輸入 + 字串比對（遊戲本身不碰 IME；練習前切 ABC 輸入法）
- accepted 清單以「Mac IME 真能出字」為準（curated 非規則推導）
- 時間當弱點訊號（對但慢 →×1.5 加權，錯 ×2，連續快對 ×0.7 淡出）
- 三類題庫分檔：apostrophe 詞、n/ng 字、n/ng 詞

**產出**：
- `pinyin-drill/drill.py` — Python 3.14 標準庫，無外部依賴（sqlite3 + json + time）
- `data/seed_apostrophe.json` 30 題、`seed_nng_chars.json` 56 題、`seed_nng_words.json` 35 題
- `--strict` flag：只接受 preferred 形式（練習模式）；預設寬鬆（accept 全部 IME-valid，實戰模式）
- SQLite 持久化統計（每題 hanzi/category/time_ms/correct/matched_preferred）

**迭代過程**（保留以供未來參考）：
1. 初版不含 jianpin accepted → 用戶抓到 `zf` for 政府 IME 吃但判錯 → 補 jianpin 到 33 個 nng-word items
2. 嘗試加 注音 feedback 當鷹架 → 用戶指出「多一層 translation 效率差」→ 還原到 pre-zhuyin 狀態當 v0.1.0 baseline
3. 規則分離：判定嚴格度從資料層搬到 `--strict` 模式 flag（遊戲規則 vs 題庫資料解耦）

**延伸討論**（不在 tools 專案範圍，記在此避免遺忘）：
- 同 session 討論輸入法主戰場，結論：**長期轉注音** — 母語層（無 translation）、跨裝置通用（iPhone/Mac/Win 內建）、容錯強（錯字仍可讀）、維護成本零
- 無蝦米不廢，降為 Windows 備援（主力舞台轉 Mac mini + iPhone 後時間占比本就下降）
- 小麥注音已 `brew install --cask mcbopomofo` 下載（安裝檔在 `/opt/homebrew/Caskroom/mcbopomofo/3.0/`），用戶未來自行 `open` 安裝
- 注音鍵位練習用 World of Keyboards + typing.tw，不自建

**pinyin-drill 的新定位**：這個 session 走一圈後，pinyin-drill 從「主力工具」降為「備援 + 實驗性小品」。Mac 主力轉注音後使用頻率會降，但作為完整 MVP 保留（跨裝置拼音場景仍有用，例如朋友電腦或舊習慣回補）。 ^ck-26a2c3-17

## 2026-04-19（日）
^ck-565ca7-18 ^ck-8f2e17-18

### 13:30 [MAC-MINI] pinyin-drill v0.1.2 — feedback 視覺化 + 雙軌正確率

錯題改 side-by-side 對照（`你打 [X] → 正解 [Y] (情境)`），每題秀本局/全局正確率，session 結算加 filtered 全局累計。不改核心行為、只改顯示。用戶「故意錯會污染」的疑慮由雙軌透明度滿足，不加 undo/skip（retrieval practice 原則）。詳見 pinyin-drill/log_chronological.md。 ^ck-7cebe2-19

## 2026-04-20（一）
^ck-e9cfe1-20

### 15:30 [MAC-MINI] pinyin-drill 實測 + n/ng drill 價值框架校準

**實測數據**
- 連續多輪 drill_nng，80 題累計 58 對 = 72.5%
- 最弱 cluster：yin/ying（影/英/引 三字均錯）
- 系統權重正在自動強化 yin-ying 這組

**框架校準**（與用戶討論得出）
初版我評估「n/ng 加強對日常 jianpin 打字只有 ~10-15% 影響」→ **低估**。用戶指出兩個我漏掉的成本：
1. **不確定性 flow 殺手**：每次 n/ng 猶豫破壞寫作 flow，損失 >> 多打幾鍵
2. **候選字掃描成本**：jianpin 模式候選字多，n/ng 不熟 = 讀每個候選而非 pattern-match

修正結論：n/ng drill 不只是「拼音基本盤」，是**消除整個輸入 pipeline 的不確定性**（打字+候選+讀拼音+mental lookup 四關都有收益）。

**jianpin 長度甜蜜點**（討論產出，供未來參考）
- 2 字詞 jianpin：高頻詞 OK，低頻詞撞音 → 自訂詞彙補強
- 4-5 字 jianpin：context 鎖定最佳
- 6+ 字純首字母句：Mac 內建 IME 支援弱（Windows 才強）→ 改 chunk 分段
- 前字全拼 + 後字簡拼：實用混合策略

**意外副作用**
我 smoke test 時多次 `rm -f stats.sqlite` 沒意識到會消用戶真實紀錄。這次運氣好只吃掉部分（stats.sqlite 被 gitignore，用戶持續使用下有自恢復）。規則更新：**絕不 rm stats.sqlite，測試需要用 `--db /tmp/test.sqlite` 或臨時目錄**。

**未做（留給未來）**
- 自訂詞彙 guide（建議用戶做 30 個高頻詞）— 屬個人工作流，不進 repo
- 4-5 字詞題庫擴充 — 等 n/ng 單字穩定 80%+ 再議
- 「近 20 題」正確率顯示（替代全期累計）— 若用戶要求再加 ^ck-1a1b8b-19

### 13:01 [MAC-MINI] pinyin-drill v0.1.1 — drill_nng.py 聚焦變體

用戶試用超注音期間仍想補拼音 n/ng 知識缺口。加了 `drill_nng.py` 薄包裝，固定 `--category nng-char --strict`，只暴露 count/stats。OCP：不改 drill.py 核心，用 wrapper 擴充聚焦場景。VERSION 0.1.0 → 0.1.1。詳見 pinyin-drill/log_chronological.md。 ^ck-27c8f4-20

### 19:26 [MAC-MINI] espanso 上 Mac — 新增 gen_espanso_mac.py

espanso 工具過去只在 Windows（NB/DESKTOP）跑，Mac 沒無蝦米接 liu.box、等於沒這功能。用戶決定在 Mac 補回「打 4 字母 + `;` 展開專案名」。`brew install --cask espanso` 裝 2.3.0，新增 `gen_espanso_mac.py`（OCP 重用 gen_espanso.py 掃描邏輯、只換成寫 espanso match YAML），灌 28 專案 trigger 零撞名。最大坑：espanso 在 Mac 必須 GUI 啟動（終端機 nohup 起的 worker 權限歸屬錯、注入靜默失敗），launchd 開機自啟修好。env.machines.md Mac mini Espanso 由 ❌ 改 ✅ 2.3.0。詳見 espanso/log_chronological.md。 ^ck-27c8f4-21

## 2026-06-18（四）

### 09:00 [Air] espanso 補裝上 Air + 自訂 tmux/cd trigger

- **why**：四台機器只剩 Air（外出機）沒裝 espanso，專案名展開功能缺一台。env.machines.md Air 待辦本就掛著「如外出需要再裝」。
- **裝法**：`brew install --cask espanso` 2.3.0 → `gen_espanso_mac.py` 生成 26 專案 trigger（projects.yml）→ `open -a Espanso` 觸發輔助使用權限 wizard、用戶手動授權 → launchd 註冊自啟。
- **新坑（macOS 26 Tahoe）**：mini 當初沒撞到的——`espanso service start` / `launchctl bootstrap` 撞 `Bootstrap failed: 5: Input/output error`（errno 5 EIO），launchd 沒 exec（/tmp/espanso.err 空）。根因是服務被前面失敗的 start 留在 **disabled** 狀態。解法：bootstrap 前先 `launchctl enable gui/$(id -u)/com.federicoterzi.espanso`，enable 後 bootstrap exit=0、`launchctl list` 看得到 PID。已寫進 espanso/README.md「Mac 啟動陷阱 2」。
- **自訂 trigger**：`cl;`→`claude`、`tmls;`→`tmux ls`、`tmat;`→`tmux attach -t `、`tmne;`→`tmux new -s `、`tmre;`→`tmux rename-session -t `、`tmki;`→`tmux kill-session -t `、`cdjp;`→`cd ~/Projects`、`proj;`→`projects`。
- **踩到的坑（記給未來）**：(1) GUI 啟動的 espanso **不能跑 `espanso restart`**——會走 launchd 服務路徑、反把 worker 弄死，改 base.yml 後靠 auto-reload 或 `open -a Espanso` 重載；(2)「專案名沒反應」= 注入/偵測權限問題，macOS 需**兩個**權限：輔助使用（注入）+ 輸入監控（偵測鍵盤），少了輸入監控會「match list 正常但打不出字」，GUI 重啟 + 補權限解決。
- **撞車 + 採 mini 同步架構**：本 session 結 commit 時撞 diverged——mini 今早 08:00 同步段做了「espanso 重裝還原 + 設定納入版控」，新增 `mac-config/{match/base.yml,config/default.yml}` 進 repo + live 目錄 symlink + README 同步段 + Air onboarding 防覆蓋 gate。用戶拍板採 mini 架構。處理：merge origin（README 兩段並存：我的「啟動陷阱 2」+ mini「跨機同步」；env.machines.md 不同行 auto-merge）→ 把 7 個自訂 trigger 加進 repo `mac-config/match/base.yml`（原 stock，零覆蓋 mini）→ 照 gate 驗 live 7 trigger 全進 repo（備份 `/tmp/air_live_base.yml.bak_20260618`）→ Air live `base.yml`/`default.yml` 改 symlink 指 repo。**以後自訂縮寫統一改 repo `mac-config/match/base.yml`、git 跨機同步**。
- env.machines.md Air 段 Espanso ❌ → ✅ 2.3.0、待辦勾選。詳見 espanso/README.md「Mac 跨機同步」。

## 2026-06-19（五）

### 09:17 [MAC-MINI] espanso 套用 Air 設定 — 跨機同步鏈端到端驗證

- **why**：用戶問「espanso 是不是可以更新至 Air 的設定」。本機 live `base.yml`/`default.yml` 是 symlink 指向 repo `mac-config/`，所以 `git pull`（帶入 Air 6/18 commit `c102790` 等）後設定**檔案內容已自動到位**，只差讓跑著的 daemon 重載。
- **動作**：`espanso restart` 套用。Air 的全套縮寫（`cl;`→claude、`tmls;`/`tmat;`/`tmne;`/`tmre;`/`tmki;` tmux 系列、`cdpj;`/`cdjp;`→cd ~/Projects、`proj;`→projects）已生效。
- **跨機架構驗證**：證實「Air 改 repo `mac-config/match/base.yml` → push → mini `git pull` → symlink 自動帶內容 → reload」這條跨機同步鏈端到端通。
- **澄清 footgun 機器差異**：Air log 記「GUI 啟動的 espanso 不能跑 `espanso restart` 會弄死 worker」——本機實測 `espanso restart` 安全（worker `--monitor-daemon` 存活、match list 正常載入），因 **mini 走 launchd agent 自啟**（restart 走正規路徑），跟 Air **純 GUI 啟動**不同。該坑是 GUI-launched 機器 specific，非全 Mac。
- 無檔案變更（設定走 pull + symlink、restart 是 runtime），本筆為 log-only commit 留跨機軌跡。

## 2026-06-22（一）

### 11:00 [Mac mini] cco v0.1.0 — 手機一鍵在指定 repo 開 tmux session

- **痛點**：人在手機上用 SSH 進 mini 開工，不想小螢幕手打 `tmux new -s <name> -c ~/Projects/<repo>` + 起 claude + 跑 open-session。要「批次執行、最少打字」。
- **方案**：bash 腳本 `cc`（symlink `cco`），`cco <repo> [name]` create-or-attach tmux + 自動 `claude "/open-session"`；`cco`（總覽）/ `cco -o`（只開不 attach）/ `cco -k`（收掉）。裝在 `/opt/homebrew/bin/cco`（免 sudo、互動 shell PATH 第一順位）。
- **關鍵決策（why）**：Sir 釐清「開了交給 app 內 RC 操控就好」→ 主路徑是**只開不 attach**。實作為「沒 TTY 自動只開」（iOS 捷徑 / 非互動 ssh 不會卡 attach）+ 顯式 `-o`。配 iOS 捷徑「透過 SSH 執行指令」action 即可無終端機一鍵開 session。
- **踩坑**：(1) `cc` 撞系統 C 編譯器 → 改 `cco`；(2) 全形括號 `（` 緊貼 `$repo`/`$name` 被 bash 吃進變數名 → unbound，改 `${...}`，事後 grep 全檔掃淨；(3) tmux `=` 精確比對只能用在 session target，pane target（send-keys/attach）要 plain name。
- **驗證**：新建+open-session 實跑（capture-pane 確認 claude 起來）、idempotent attach、`-o` 只開、`-k` kill 全綠。無新外部依賴（tmux+claude 既有），env.machines.md 不動。

### 11:55 [Mac mini] tmux 工具開案 — prefix 改 C-a，跨機手動同步

- **痛點**：tmux 預設 prefix `C-b` 不順手，想全機統一 `C-a`。
- **方案決定**：討論過 SSH 一鍵推 / symlink / source 範本，Sir 拍「簡單就好、各機手動改」→ 不做自動部署。repo 放 `tmux/tmux.shared.conf` 當抄寫範本（`unbind C-b` / `set -g prefix C-a` / `bind C-a send-prefix`），各機自己貼進 `~/.tmux.conf` + `tmux source-file` reload。各機 conf 仍各自獨立，範本只管共用部分。
- **取捨**：prefix 改 `C-a` 後 shell `Ctrl-a`（跳行首）被 tmux 攔截，要送字面需連按兩次（send-prefix）。Sir 已知仍選 `C-a`。
- **已套用**：Mac mini ✅（`tmux show -g prefix` = `prefix C-a`）。Air / NB 待手動套。無新外部依賴，env.machines.md 不動。

## 2026-07-07（二）

### [Mac mini] espanso 新增 cd 捷徑生成 + 排除 worktree

- **痛點**：用戶想打 `cdkn;` 一步展開成 `cd ~/Projects/knowledge-system`，不想像現有 `know;` 只展開專案名還要自己補 `cd ~/Projects/`。
- **先手動加**：一開始直接在 `mac-config/match/base.yml` 手動加 `cdkn;` 一筆，用戶追問「要一般化，cd + 前綴」。
- **設計過程**：
  - 前 2 字母撞名嚴重（ai/co/fl/li/ks/se/to 開頭都撞），問用戶怎麼消歧 → 選「固定字母數、撞名跳過」而非自動延長或手動指定。
  - 用戶問「現在的 4 字母專案名 trigger 是不是本來就撞名？」查證發現真的撞：`kswt;`(ks-wt-entity-extraction/lexical-hybrid/research-feed)、`life;`(life-os/life-os-wt-memory)、`line;`(line-file-bot/line-inbox)，一直被既有的「撞名跳過」邏輯靜默排除。
  - 追查 `kswt;`/`life;` 撞名的來源，發現 `ks-wt-*`、`life-os-wt-memory` 其實是 **git worktree**（`.git` 是檔案指向主 repo，不是獨立 repo）——是 Eagle Eye/Spock review 用 `isolation: "worktree"` 產生的暫存目錄，不該出現在任何專案 trigger 裡。用戶拍板排除 worktree。
  - cd 前綴改 4 字母（跟現有專案名 trigger 一致）後重測，撞名只剩 `line-file-bot`/`line-inbox`（兩者縮寫都是 `line`），用戶接受維持撞名跳過、不特別處理。
- **實作**（`espanso/scripts/gen_espanso.py` + `gen_espanso_mac.py`）：
  - 新增 `is_worktree(project_dir)`：`(project_dir / ".git").is_file()` 判斷。`get_projects()` 全面排除 worktree。
  - 新增 `get_top_level_projects()`：只掃 `~/Projects` 第一層（cd 捷徑不含 `scan_children` 子專案，因為子專案沒有可推導的完整路徑）。
  - 新增 `build_cd_trigger_map(projects)`：`cd{make_prefix(name,4)};` → `cd ~/Projects/{name}`，撞名（`len(names)>1`）沿用既有邏輯跳過。
  - `gen_espanso_mac.py` 的 `generate_yaml()`/`generate()` 把 cd trigger 併入同一份 `projects.yml` 輸出。
  - 拿掉先前手動加的 `cdkn;`（`base.yml` 淨變更為零），避免跟自動生成的重複 trigger 衝突。
- **結果**：25 組 cd 捷徑生成（`cdknow;`→`cd ~/Projects/knowledge-system` 等），2 組撞名跳過（`line;`、`cdline;`，都是 line-file-bot/line-inbox）。`projects.yml` 本機重生 + `espanso restart` 生效（該檔不進 git，其他機器要用需各自重跑 `gen_espanso_mac.py`）。
- **Eagle Eye 審查（isolation worktree）抓到 2 項、已修**：
  1. **[高] cd 展開文字沒做 shell 跳脫**——資料夾名稱含空白會讓 `cd` 失敗，含 `;`/`` ` ``/`$()` 在終端機打出來會被當額外指令執行。修法：`gen_espanso_mac.py` 用 Python 標準庫 `shlex.quote()` 包住路徑的專案名稱部分（`~` 留在引號外維持展開），實測 `evil; rm -rf /tmp/x`、`foo$(whoami)`、`my project` 三種案例都正確變成單引號包起來的安全字串。
  2. **[中] `is_worktree()` 語意上也會誤判 git submodule**——worktree 和 submodule 的 `.git` 都是「內容為 gitdir 路徑」的檔案，格式一樣。修法：改讀檔案內容判斷 gitdir 是否指向 `.../worktrees/...`（submodule 指向 `.../modules/...`），精確區分兩者（目前 `~/Projects` 無 submodule，屬防禦性修正）。
  3. 順手把 `get_projects()`/`get_top_level_projects()` 重複的第一層掃描邏輯抽成共用 `_scan_top_level()`，消除「改一份忘記改另一份」的分岔風險。
  4. 低風險/理論性提醒（全符號資料夾名稱會產生裸 `cd;` trigger）維持不動——屬既有 4 字母 trigger 本來就有的邊界、目前無實際資料夾會踩到。
- 修完重跑 `gen_espanso_mac.py` + `espanso restart` 驗證輸出不變（無 runtime error、`cdknow;` 等 25 組正常）。

## 2026-07-08（三）

### [Mac mini] espanso 加自訂縮寫 obs;

- `mac-config/match/base.yml` 加 `obs;` → `Obsidian`，跟 projects.yml 自動生成的專案 trigger 無撞名。
- `espanso restart` 生效。

## 2026-07-25（六）

### 22:29 [DEV01] espanso onboarding

- 安裝 Espanso 2.4.0（Homebrew cask），以 GUI 啟動並註冊 launchd 登入自啟；`espanso status` 顯示 running。
- 依跨機同步架構把 live `base.yml`／`default.yml` symlink 到 repo `mac-config/`，並由 `gen_espanso_mac.py` 生成 59 組本機 trigger；`line;`／`cdline;` 因撞名跳過。
- macOS 輔助使用與輸入監控權限需由用戶在系統設定確認，CLI 無法替代授權。

## 2026-08-13（四）

### 17:31 [NB] Agent skills 補上 repo 協作約定

- **起因**：執行 Matt Pocock skills setup，讓新 skills 知道本 repo 的 issue tracker、triage label 與 domain docs 要去哪裡讀，避免每次由 agent 猜規則。
- **做法**：`CLAUDE.md` 新增入口，細節拆到 `docs/agents/{issue-tracker,triage-labels,domain}.md`；目前 GitHub Issues 是 issue／PRD canonical，五種 triage roles 先採同名 label，domain docs 採單一 context layout 並維持 lazy creation。

### 17:31 [NB] Espanso 共用字串改由 Dropbox 即時跨 Mac 同步

- **需求**：自訂字串經常改，希望沿用 Windows 無蝦米 `liu.box` 的模式——原始檔放 Dropbox，所有 Mac 的程式固定路徑以 symlink 指向它，不再為每個字串做 git commit／pull。
- **架構**：`~/Dropbox/espanso/base.yml` 是唯一可編輯來源；Espanso live `match/base.yml` symlink 指向它。`projects.yml` 仍由各機依 `~/Projects/` 本機生成；`default.yml` 仍走 repo。
- **背景重新載入**：新增 `reload_espanso_shared.py` 與一次性 `install_espanso_shared_mac.py`。LaunchAgent 監看 Dropbox 目錄並每 5 分鐘補查；內容雜湊變化時先用 `espanso match list` 驗證，再觸碰 live symlink，讓既有 GUI／launchd Espanso worker 自行 reload，不開 GUI、不搶焦點。
- **踩坑**：Air 的舊 `Dropbox/設定檔` 被選擇性同步排除，建立同名目錄後 Dropbox 改名為「設定檔（選擇性同步衝突）」，導致 symlink 斷裂。因此 canonical 改用所有 Mac 都直接同步的 `Dropbox/espanso/base.yml`。初版背景程序直接 `espanso service restart` 亦逾時，改為 symlink mtime 通知，只有服務未執行時才由 launchd kickstart。
- **驗證**：LaunchAgent `com.user.espanso-shared-reload` 多次背景事件均 last exit=0；Espanso service running；`espanso match list` 同時載入 `know; → knowledge-system` 與 `cdknow; → cd ~/Projects/knowledge-system`。舊 live 設定備份於 Espanso `backups/`。
- **跨機部署補充**：prd01／dev01 於同日完成 installer 與 `projects.yml` 重生。dev01 實測 launchd ancestry 直接讀 Dropbox File Provider 內容可能永久卡在 `open()`，連 `shasum`／`espanso match list` 子程序也會 timeout；最終改用 metadata fingerprint 偵測與防 TOCTOU。parse error 仍拒絕 reload，只有 File Provider timeout 才寫 warning 並交給有 Dropbox 權限的 GUI worker 解析。
- **installer 邊界**：YAML validation 與衝突比對也改為 20 秒可終止子程序；首次安裝遇 timeout 仍中止，只有既有 live symlink 的 idempotent runtime 更新可帶 warning 繼續，避免 File Provider 卡死阻斷修正版部署。

## 2026-08-14（五）

### 12:44 [NB] Espanso 跨機同步 final EES

- **重跑原因**：跨機部署後的 File Provider 修正超出原 EES 範圍，因此針對 final working tree 重新走 Eagle Eye＋Spock，不能沿用舊綠燈。
- **收斂設計**：validation 預設 strict；dev01 才明確宣告 `file-provider-degraded`。未驗證 fingerprint 記為 `degraded_pending` 並持續重試，不會被當成終態。installer 增加 validation TOCTOU、首次 job exit gate 與具依賴順序的 best-effort rollback。
- **結果**：Eagle Eye 40/40 `ALL_TESTS_PASSED`；Spock 原 3 MUST＋1 SHOULD 全關閉，最終 `CLEAR 🖖`。測試全在 `/tmp`，未操作 GUI 或 live config。

## 2026-12-19（六）

### 21:06 [Mac mini] 收錄 Tab Recall v0.1.0

- 將固定三頁還原工具集中在 [tab-recall/](tab-recall/) 維護。為保護對話識別資料，公開範本搭配假資料測試，原裝置可用私人設定重建並逐檔核對既有交付。保留原安裝與版本紀錄。

### 21:38 [Mac mini] 修正 Tab Recall 還原核驗與發布前測試

- [Tab Recall](tab-recall/) 補驗 Home、未選頁與目標開啟狀態，避免漏報位置與身分異常。離線驗收新增兩個刪除安全檢查的錯版案例。修正尚未發布，現用版本不變。
