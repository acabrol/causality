# 《Causality》

## 📥 免費下載《快速入門》PDF

**[英文版 — 下載 PDF](https://github.com/acabrol/causality/raw/main/downloads/Causality-Quickstart-EN.pdf)** · **[法文版 — 下載 PDF](https://github.com/acabrol/causality/raw/main/downloads/Causality-Quickstart-FR.pdf)**

[下載各版本 PDF（GitHub Releases）](https://github.com/acabrol/causality/releases)

[English version](../../README.md) · [法文版（遊戲設計以此版為準）](../fr/README.md)

本頁與連結的繁體中文文件為社群譯本，依 CC0 1.0 釋出。PDF 目前只有英文版和法文版。

這本手冊可以單獨使用，內容包括遊戲規則、〈玻璃熱協定〉劇本（入門與進階模式）、可點選跳轉的目錄，以及全部 7 張 Mermaid 圖表。圖表都已轉成清晰易讀的向量圖，分別呈現隱藏與可見的時間線、共用圖板、回合流程、Main Timeline、因果圖和兩張 GitGraph。手冊另附 Rewind 速查表、Investigator 角色卡、隨身物品欄與自由筆記區，以及可列印的 4 張空白時間線圖板和證據卡。劇本和證據卡含有僅供主持人（GM）閱讀的劇情祕密。玩家簡報和角色卡另有標示。

《**Causality**》**是一款合作調查因果的桌上角色扮演遊戲，供 2 至 5 名玩家和 1 名主持人同樂**。

在這個世界裡，**時間並不存在**。我們感知到的是一條條前後一致的因果鏈，每件事都是先前事件造成的結果。因果鏈可以逆向展開，就像黏性流體可以反向流動一樣。

根據遊戲世界的宇宙觀，因果源自波動般的資訊。資訊從一個狀態傳播到下一個狀態，於是從原因就能推導出結果狀態。原初奇點孕育出多個宇宙。宇宙之間的虛空不斷膨脹，阻斷了所有已知的資訊交換方式，除非日後發現相反的證據。

玩家扮演調查因果的 **Investigator**，使用名為 **System** 的複雜科學裝置。這套裝置結合了量子電腦與微型黑洞的質量和能量特性。在遊戲設定中，研究人員以**廣義因果定理**取代時間要素，統一了量子力學與時空理論，System 就是這項研究的成果。

System 以 **Main Timeline** 為中心開啟 **Causality Gate**。Investigator 在 **Branch**（又稱 **Branched Timeline**）裡讓過去的成因重新發揮作用，並在其中採取行動。接著，他們嘗試把 Branch **Merge** 回 Main Timeline，回到 **Now**。透過 Causality Gate 可以進入的因果結構稱為 **Time Flow**。

**Rewind Dice 代表暗能量膠囊**，是驅動 System 所需的消耗品。每次介入都必須讓現在維持前後一致。改變成因可能會毀掉證據，甚至抹去 Investigator 得以存在的條件。Investigator 親身經歷過的 Branch 如果未能整合，就會加重他們的認知負擔，甚至讓他們陷入瘋狂。這項負擔以**心智負荷**（Mental Load）衡量。

[宇宙與 System 的基本原理](./universe-and-system.md)說明了這套運作原理，並介紹用來具體呈現原理的庫埃特流槽示範。

## 遊戲特色

- **不是時間旅行**：過去不是一個地方。現在是過去種種成因所造成、如今可以觀察到的結果。
- **因果調查**：玩家從 Fact、Condition 和 Evidence 之間的關聯，重建隱藏的因果鏈。
- **Branched Timeline 裡的現實**：Investigator 開啟暫時的 Branched Timeline，試試採取不同行動會有什麼結果。
- **Merge 衝突**：必須把 Branched Timeline 整合回 Main Timeline，又不能破壞關鍵 Fact。
- **Time Flow 圖**：Main Timeline 和每條 Branched Timeline 一起構成延伸至 Now 的 Time Flow。
- **心理壓力**：尚未 Merged 的 Branched Timeline 會留下記憶，即使記憶中的現實早已不復存在。
- **規則簡單，角色能力以常人為準**：Investigator 起始心智負荷為 0，生命值為 10。
- **戰鬥快速**：攻擊自動命中，只需擲傷害骰。
- **使用經典桌遊骰**：每名 Investigator 都會拿到一套經典的《龍與地下城》骰子。
- **Rewind Dice 代表有限的能量**：使用 d4、d6、d8、d10、d12 和 d20，可以讓因果倒回到 Time Flow 的 20 個 Time Unit 之中的某一個。
- **Rewind Percentage 取決於距離**：用同一顆骰子，Rewind 距離短就比較安全，距離越長就越危險。

## 核心概念

遊戲從 Now 開始。Now 就是宇宙目前可觀察到的狀態，由過去的因果造就。主持人事先準備好隱藏的因果結構，包括 Fact、Condition、相依關係和 Evidence。玩家拿到初步線索後，把已確認的 Fact 放上共用的 Main Timeline，再用 Rewind Dice 在 Time Flow 中較早的 Time Unit 開啟 Branched Timeline。

Branched Timeline 準備就緒後，大家就可以嘗試 **Merge**。Branched Timeline 會在 Now 完成 Merged：System 從起始的 Time Unit 開始，讓因果一路重演到現在，檢查由此產生的 Main Timeline 是否仍然前後一致。遇到 Minor Conflict，玩家要做出選擇，並透過百分比行動擲骰來解決衝突。擲骰結果會因心智負荷而降低。遇到 Major Conflict，則需要採取新的行動來改變因果，或另開 Branched Timeline 加以修正。

只要 Investigator 解開謎團、System 耗盡能量，或最後的 Main Timeline 不再保有原來的 Now，遊戲就結束。

## 重要術語

所有語言版本都保留以下核心遊戲術語的英文原文：

| 術語 | 意義 |
|---|---|
| Main Timeline | 大家共享、目前可以觀察到的世界狀態。 |
| Causality Gate | System 以 Main Timeline 為中心開啟的入口，經此可以進入 Time Flow。 |
| Branch | Branched Timeline 的簡稱，指 Investigator 在其中採取行動的另一種現實。 |
| Branched Timeline | Investigator 暫時開啟的另一條因果演變路徑。 |
| Time Flow | 已開啟的整體時間結構，由 Main Timeline 和所有延伸至 Now 的 Branched Timeline 組成。 |
| Now | 宇宙目前可觀察到的狀態，由過去的因果造就。 |
| Time Unit | Time Flow 內 20 個具有 Atomic 特性且編有號碼的狀態之一。 |
| Atomic | 一項規則特性，表示 Time Unit 不可以分割，也不可以從其中某個更短的時段進入。 |
| System | 結合量子電腦和微型黑洞的裝置，可以開啟 Causality Gate，讓人進入 Time Flow。 |
| Counter-System | Time Offender 使用的 System。運作方式與 Investigator 的 System 相同，另取名稱是為了方便大家在遊戲中區分敵我雙方的行動。 |
| Investigator | 使用 System 的玩家角色。 |
| Time Offender | 由主持人操控的敵對非玩家角色，至少有一項目標與玩家相牴觸。劇本裡可以只有一名 Time Offender，也可以有多名 Time Offender 彼此合作，或為了各自的目標互相競爭。 |
| Rewind Dice | 6 顆骰子，代表開啟 Branch 時花費的暗能量膠囊：d4、d6、d8、d10、d12 和 d20。 |
| Rewind Percentage | 依照 `Rewind Die 點數 / Rewind 距離 x 100` 算出的開啟分數。 |
| Branched | 在某個 Time Unit 開啟 Branched Timeline 的動作。 |
| Merged | 結算 Branched Timeline 並將其整合回 Now 的動作。 |

## 靈感來源

《Causality》的靈感來自 Aetherco／Dreamcatcher 出版的時間旅行角色扮演遊戲[《Continuum: Roleplaying in the Yet》](http://www.aetherco.com/continuum/)。《Causality》保留了原作引人入勝的幾個要素：嚴謹推演干預時間的後果、悖論帶來的壓力，以及前後一致的現實。不過，遊戲的核心設定不再是親身穿越時間，而是讓因果重演。

## 文件

- [美術方向 —《Causality》與《Contamination》](../../docs/visual-style.md)：已定案的封面概念設計、配色、圖像語彙和 PDF 排版規則。

- [宇宙與 System](./universe-and-system.md)：廣義因果、可逆性、Causality Gate、暗能量膠囊和認知負擔。
- [NotebookLM 素材 — 玻璃熱協定](../../docs/notebooklm-presentation-source.md)：以[玻璃熱協定](./scenarios/glass-fever-protocol-gm-prep.md)為主軸，供製作出版商、投資人和玩家簡報的英文素材，附前導文案和用來生成不透露劇情內容的提示詞。
- [NotebookLM 機密附錄](../../docs/notebooklm-confidential-appendix.md)：供主持人或出版人員使用的劇本祕密與編輯審查重點，請勿納入公開簡報。
- [出版商與投資人簡報素材](../../docs/presentation-source.md)：提案文案、專案基本資料、劇本引子、前導宣傳與投影片大綱、出版方向建議，以及對外使用前須補齊的資訊。
- [遊戲設計](./game-design.md)：完整規則與設計參考資料。
- [主持人指南](./game-master-guide.md)：供主持人設計劇本與帶團的實用指南。
- [快速入門](./quickstart.md)：準備與主持首次試玩的精簡指南。
- [Investigator 角色卡](./investigator-sheet.md)：供試玩使用，可以列印。
- [Rewind Dice 速查表](./abacus/README.md)：每種骰子各有一頁，方便遊戲中查閱 Rewind Percentage 結果。
- [時間敘事手法一覽](./temporal-effect-ideas.md)：列出各種時間相關的情節機制與敘事效果，說明哪些可以搭配使用。
- [設計筆記](./design-notes.md)：公式、設計決策和世界觀基礎。
- [遊玩流程索引](./playthrough-index.md)：各劇本遊玩流程詳解的索引。
- [玻璃熱協定](./scenarios/glass-fever-protocol-gm-prep.md)：推薦的入門劇本，提供入門模式和加入 Time Offender 的進階模式。
- [灰燼營](./scenarios/ashfall-battalion-gm-prep.md)：以戰術調查為主軸的時間迴圈劇本，戰場上另有 Counter-System。
- [鐘錶匠的孩子](./scenarios/clockmakers-child-gm-prep.md)：以時鐘調速器和鑄造廠晚會為核心，探討家族起源悖論的劇本。
- [鐵證人](./scenarios/iron-witness-gm-prep.md)：圍繞檔案起源展開的求生劇本，還有一名使用 Counter-System 的特工緊追不捨。
- [公開紀錄陷阱](./scenarios/public-record-trap-gm-prep.md)：以公開紀錄設下身分陷阱的劇本，涉及市政府的 Counter-System。
- [NotebookLM 入門介紹套件提示詞](../../docs/notebooklm-discovery-kit-prompts.md)：用來製作公開簡報、前導宣傳和資訊圖表的提示詞。
- [語言支援](../README.md)：目前的多語言文件架構。
- [法文版](../fr/README.md)：法文文件索引與譯文。

## 文件對照

完整的英法文文件對照表見[語言支援](../README.md#document-correspondence)。

## 主要遊戲循環

以下循環說明整體調查流程。每回合的步驟請見[《快速入門》回合流程圖](./quickstart.md#回合流程)。

```text
1. 研究 Evidence 和 Main Timeline。
2. 選定調查目標。
3. 選擇要探索的 Time Unit。
4. 花費一顆 Rewind Die 開啟 Branched Timeline。
5. 在 Branched Timeline 裡採取行動。
6. 新增、移除或修改 Fact。
7. 嘗試 Merge。
8. 解決衝突。
9. 更新 Main Timeline。
10. 輪到行動的玩家在自己的回合結束時，重新計算心智負荷。
11. 繼續調查，直到解開謎團或 System 耗盡能量。
```

## 建議的 GitHub 主題標籤

`tabletop-rpg`, `ttrpg`, `role-playing-game`, `narrative-game`, `investigation-game`, `storytelling`, `game-design`, `dice-system`, `cooperative-game`, `branching-timelines`, `causal-reasoning`, `mystery-game`

## 建置《快速入門》PDF

建置時仍以 Markdown 檔案為原始檔。若要重新產生兩個版本的 PDF，請安裝 Python 3、`reportlab`、`lxml`、Pandoc 和 DejaVu Sans 字型。建置程式會直接將 Markdown 圖表繪製成向量圖。請在簽出的專案目錄中執行 `python scripts/build_quickstart.py`。產生的檔案會存放在 `downloads/`。

## 參與貢獻

如要回報問題、提出遊戲平衡調整建議、投稿劇本或維護雙語文件，請參閱[貢獻指南](./CONTRIBUTING.md)。

## 目前進度

《Causality》目前仍是設計草稿，規則雛形已可供試玩。部分機制仍需透過實際遊玩來調整平衡，包括 Rewind Dice 的擲骰結果、戰鬥傷害和最終偏離程度的懲罰。
