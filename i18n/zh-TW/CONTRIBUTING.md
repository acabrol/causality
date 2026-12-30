# 參與《Causality》的創作

《Causality》採用 [CC0 1.0 通用版](../../LICENSE)（公眾領域）發布。歡迎以任何形式參與。

## 如何參與

### 回報規則問題

如果你發現規則前後不一致、措辭不清，或實際玩起來行不通：

1. 開立 issue，加上 `rules` 標籤。
2. 說明問題，並指出問題出在哪份文件、哪個章節。
3. 如果可以，請描述遊戲中出現這個問題的情境。

### 提出平衡調整建議

《Causality》目前正積極展開試玩。如果你的資料或經驗顯示某項機制需要微調：

1. 開立 issue，加上 `balance` 標籤。
2. 描述遊戲中發生的事。
3. 提出調整建議並說明理由。

### 投稿劇本

歡迎投稿新劇本。請以[劇本範本](./game-master-guide.md#劇本範本)為基礎撰寫。

1. 在 `docs/scenarios/` 建立英文版。
2. 將檔案命名為 `scenario-name-gm-prep.md`。
3. 如果可以，請在 `i18n/fr/scenarios/` 建立法文版。

### 改善文件

修正錯字、把規則寫得更清楚、改良範例，或加上圖解。

## 語言與術語

- **主要出版語言**是英文。`/docs/` 下的檔案是對外發布的英文譯本。
- **遊戲設計的基準語言**是法文。如果語意或規則有任何出入，以 `/i18n/fr/` 下的檔案為準。
- **遊戲術語**在所有語言版本中都保留英文：Main Timeline、Branched Timeline、Time Flow、Now、Time Unit (TU)、Atomic、System、Counter-System、Investigator、Time Offender、Rewind Dice、Rewind Percentage、Merged、Branched、Minor Conflict、Major Conflict、Evidence、Fact、Condition、Causal Table。

## 同步更新流程

更新規則或劇本時：

1. 先將核准的設計變更記入法文原稿，再翻譯成英文。歡迎以英文投稿，但稿件必須先與法文原稿核對，確認內容一致後才能採用。
2. 一併更新兩種語言的對應文件。請查閱[雙語文件索引](../README.md#document-correspondence)，找出對應的文件。
3. 法文版中的遊戲術語仍保留英文。
4. 如果變更影響擲骰表，請用 `scripts/simulate_dice_rolls.py --abacus` 重新產生速查表檔案。

## 檔案命名慣例

| 類型 | 英文版路徑 | 法文版路徑 |
|---|---|---|
| 專案說明 | `README.md` | `i18n/fr/README.md` |
| 參與指南 | `CONTRIBUTING.md` | `i18n/fr/CONTRIBUTING.md` |
| 劇本 | `docs/scenarios/scenario-name-gm-prep.md` | `i18n/fr/scenarios/nom-scenario-preparation-mj.md` |
| 速查表 | `docs/abacus/dN.md` | `i18n/fr/abaques/dN.md` |
| 核心規則 | `docs/game-design.md` | `i18n/fr/causalite-jeu-de-role.md` |
| 主持人（GM）指南 | `docs/game-master-guide.md` | `i18n/fr/guide-maitre-de-jeu.md` |
| 快速入門 | `docs/quickstart.md` | `i18n/fr/quickstart.md` |
| Investigator 角色卡 | `docs/investigator-sheet.md` | `i18n/fr/fiche-investigator.md` |

## 程式碼風格

`scripts/` 下的 Python 指令稿採用：

- Python 3.8+，不需安裝外部套件。
- 型別提示與 `dataclasses`。
- `secrets` 模組，讓擲骰結果的隨機性達到密碼學等級。

## 有疑問嗎？

如果你對打算提交的內容有疑問，請先開立 issue 討論，再提交 pull request。
