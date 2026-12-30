# 《Causality》快速入門

這份指南提供基本架構，讓你可以帶大家首次試玩《**Causality**》。

《**Causality**》**是款合作調查因果的桌上角色扮演遊戲，適合 2 到 5 位玩家和 1 位主持人（GM）一起玩**。在這個世界裡，時間並不存在。角色感知到的是前後一致的因果鏈，而 **System** 可以倒轉因果鏈，讓一切重新上演。

System 結合了量子電腦與微型黑洞的質量和能量特性。依照這套虛構設定，研究人員統合量子力學與時空時，運用**廣義因果定理**取代了時間這個要素，因而開發出 System。

System 以 **Main Timeline** 為中心開啟 **Causality Gate**，讓人得以進入 **Time Flow**。玩家探索 **Branch**（**Branched Timeline** 的簡稱），再嘗試 **Merge**，回到大家共有的 **Now**。玩家手上的 Rewind Dice 代表**暗能量膠囊**。尚未整合的 Branch 會加重角色的認知負擔，遊戲中以**心智負荷**（Mental Load）表示。

你可以用黏性流體可逆流動的景象，說明因果如何重新上演。[宇宙與 System](./universe-and-system.md)裡有參考影片和完整的詞彙表。

《Causality》的靈感來自[《Continuum: Roleplaying in the Yet》](http://www.aetherco.com/continuum/)，但兩者的基本設定不同：玩家調查因果鏈，讓 Branched Timeline 重新上演，而不是親身穿越時空。

## 第一個劇本

建議從[〈玻璃熱協定〉](./scenarios/glass-fever-protocol-gm-prep.md)開始玩。劇本先提供一套簡單的入門流程，沒有 Time Offender，接著再用完整的遊戲流程示範全套規則。

## 你需要準備

- 1 位主持人。
- 2 到 5 位玩家。
- 白板、一大張紙或共用數位圖板。
- 索引卡或便利貼，用來記錄 Fact、Evidence、Branched Timeline 和衝突。
- 每位 Investigator 各一套標準《龍與地下城》骰組：d4、d6、d8、d10、百分位 d10、d12 和 d20。
- Rewind Dice 包括 d4、d6、d8、d10、d12 和 d20。每顆骰子代表一顆暗能量膠囊，嘗試開啟 Branch 就要花費一顆。
- 百分比行動擲骰使用百分位 d10。骰面 `00` 算 `0`，不是 `100`。
- 傷害擲骰使用 d4、d6、d8 和 d10。

## 桌面配置

畫一條 Main Timeline，正好劃分成 20 個 Atomic Time Unit（TU），再把 Now 標為 Time Unit 0。Time Flow 在此刻之前總有 20 個預先設定好的 Time Unit。

在故事裡，System 會在這條 Main Timeline 上開啟 Causality Gate。開啟後，大家就可以使用這張圖。接下來要嘗試開啟 Branch，就要花費膠囊，照一般的 Rewind 規則處理。

```text
TU20 -- TU19 -- TU18 -- ... -- TU02 -- TU01 -- TU00 / Now
最早                                        最晚     現在
```

預先設定好的因果狀態中，Time Unit 20 最早，Time Unit 1 則最接近此刻。遊戲開始時，Now 位於 Time Unit 0。每個 Time Unit 都是 Atomic，不可再分。玩家不能 Rewind 到某個 Time Unit 內更短的時段，也不能選擇兩個 Time Unit 之間的時間點。劇本只規定每個完整的 Time Unit 代表多長的時間，可能是幾小時、幾天、幾年或幾世紀。

## 兩條時間線

- **GM 的隱藏時間線**：GM 手上有完整的參考年表，列出預先設定好的事件、事實、各項事實的條件與相依關係、線索，以及劇本的真相。玩家看不到這條時間線。
- **玩家看得見的 Main Timeline**：一開始，這條時間線上只有已經揭露並確認的事實。隨著 GM 描述角色感知到的事物，或是 Merge 確立了新的事實，玩家會逐步重建這條時間線。大家共享找到的線索，假設則要和已確認的事實分開記錄。玩家開啟後還沒關閉的 Branched Timeline 就畫在旁邊。

```mermaid
flowchart TD
  H01["GM 的隱藏時間線<br/>完整年表、預先設定好的事實與線索"] --> H02["GM 揭露角色感知得到的事物"]
  H02 --> H03["玩家看得見的 Main Timeline<br/>只列出已揭露並確認的事實"]
```

## 共用一條時間線，分兩側記錄

畫一條大家都看得見的 Main Timeline。GM 坐在線的一側，玩家坐在另一側。

- **GM 這一側**：GM 親自把揭露的事實、線索和其他資訊，寫在自己這一側對應的 Time Unit 旁。
- **玩家這一側**：玩家在自己這一側寫下各自的資訊，包括自己確立的事實、找到的線索，以及介入造成的後果。自己的 Branched Timeline 也畫在這一側，並加上註記。
- **每人用不同顏色的筆**：建議 GM 和每位玩家各用一種顏色。這樣一眼就能看出誰在何時、何處寫了什麼或改了什麼。也可以加上姓名縮寫，方便閱讀黑白影本。

**桌面配置**（**依首次試玩的經驗**）。準備可以書寫的紙張，最好用兩張橫放的 A4 紙，在 TU10 處拼接，也可以用一大張紙。在線的兩側以相反方向標出每個 Time Unit，讓大家坐在自己的位子上就能讀到同一個 Time Unit。兩側都要留出寫字和畫圖的空間。

- GM 用一般鉛筆，在對應的 TU 旁寫下自己揭露的事實和線索。隱藏時間線另外畫在一張紙上，放在玩家看不到的地方。
- 每位玩家選一種主色，並在 Branch 的起點寫下自己的姓名縮寫。也可以搭配其他顏色（例如同一位玩家用藍色和黃色），只要每條 Branch 都有 ID，圖例也標示清楚就好。紅色、藍色、黃色和鉛筆的灰色在規則上都沒有特殊意義。
- 從選定的 TU 朝 Now 畫出一條 Branch，把這條 Branch 上的事件、線索和介入都記在上面。即使 Branch 仍開著或開啟失敗，也要保留畫過的痕跡。等 GM 確認 Merge 後，才把 Branch 上的 Fact 轉記到 Main Timeline。
- 在共用圖板上，把假設和已確認的事實區分開來。玩家覺得有幫助的話，可以自由整理自己的調查筆記或線索清單。這套規則不要求大家正式登記證據。角色卡用來記錄角色的資源、隨身物品和傷勢。

快速入門 PDF 內附可列印的空白圖板（共用的 Main Timeline 和 GM 的隱藏時間線各兩張），另有個人隨身物品欄和自由筆記區。用來追蹤進度的記號和符號只是遊戲輔助工具，不是新規則。

```mermaid
flowchart TD
  B01["GM 這一側<br/>GM 揭露的資訊"] --> B02["大家都看得見的 Main Timeline<br/>TU20 → TU00 / Now"]
  B02 --> B03["玩家這一側<br/>玩家各自的資訊與 Branch"]
  B03 --> B04["每人用一種顏色的筆<br/>GM 和每位玩家各一種"]
```

## 主持人的準備工作

準備 GM 的隱藏時間線和一份不公開的 Causal Table：

| ID | Condition | Fact | Evidence |
|---|---|---|---|
| F01 | 必須成立的條件 | 發生的事實 | 這項事實留下的痕跡 |
| F02 | F01 成立 | 後來發生的事實 | 檔案、物品、證人、記憶或影音紀錄 |

不要公開完整的表格。只揭露玩家能證明的事實。

準備一份初始案件卷宗，裡面放幾條線索。根據這些線索，把第一批確認的事實標在 Main Timeline 上。

如果劇本中有 **Time Offender**，就把這個角色設定為由主持人操控的敵對非玩家角色，至少有一項目標與玩家相牴觸。Time Offender 使用的 System 和 Investigator 的 System 運作方式相同。這套敵方的 System 通常稱為 **Counter-System**。決定 Time Offender 要保護或破壞哪些 Fact、哪些 Evidence 可以讓他們露出馬腳，以及他們可以花費哪些 Counter-System 資源。也要決定他們是單獨行動、與其他 Time Offender 合作，還是彼此競爭。

## 角色設定

為每位 Investigator 準備：

- 姓名和職責；
- 初始心智負荷 0；
- 10 點生命值；
- 一套標準《龍與地下城》骰組，其中的 Rewind Dice 代表個人可用的 System 能量。

首次測試時，所有 Investigator 都是普通人。只有劇本需要能力超乎常人的角色時，才做調整。

## 回合流程

```mermaid
flowchart TD
  T01["1. GM 描述情況<br/>揭露角色感知得到的事實與線索"] --> T02["2. 玩家選擇行動"]
  T02 --> T03["A. 跳回過去<br/>從 Now 出發，花費一顆 Rewind Die"]
  T02 --> T04["B. Merge 一條 Branch<br/>朝 Now 的方向"]
  T02 --> T05["C. 人能做的行動<br/>就在角色所在的時間與地點"]
  T03 --> T06["3. GM 判定並描述結果<br/>後果、事實與線索"]
  T04 --> T06
  T05 --> T06
  T06 --> T07["4. 重新計算心智負荷"]
  T07 --> T08["下一位玩家"]
  T08 --> T01
```

每個回合，GM 和玩家都依照同一套流程行動。

1. **GM 描述情況**。說明角色感知到什麼，揭露角色可以取得的線索，並把決定揭露的事實加到對應的時間線上。隱藏年表和尚未發現的事實仍然只有 GM 知道。
2. **玩家決定角色要做什麼**。行動分成三類：
   - **從 Now 跳回過去**：選擇一個 Time Unit，花費一顆 Rewind Die，嘗試開啟一條 Branched Timeline。
   - **嘗試朝 Now 的方向 Merge**：把一條 Branched Timeline 造成的後果整合到 Main Timeline 上。
   - **一般行動**：只要是人在角色所在的時間與地點做得到的事都可以，例如觀察、移動、向人問話、尋找線索、試著解決衝突等。
3. **GM 判定結果**。視需要套用規則，描述行動的後果，以及角色現在感知得到的一切，再更新相關的時間線和線索。
4. **結束回合**。重新計算這回合行動的角色有多少心智負荷，接著輪到下一位玩家。

### 回合範例

> Alice 的心智負荷是 0，生命值是 10，手上還有 d8 和 d12。GM 說明案件卷宗的內容：Main Timeline 在 TU14 有一段空白，線索則顯示時間戳記有異常。Alice 決定從 Now 跳回 TU14。
>
> 她花費一顆 **d12**，擲出 **9**。Rewind 距離是 14，所以 Rewind Percentage 為 `(9 / 14) x 100 ≈ 64.29%`：**部分成功，但有後果**。
>
> 主持人擲一顆 **d10** 查負面後果表，擲出 **4**：Alice 抵達的 Time Unit 正確，地點卻不對。她人在建築物外面，不在裡面。
>
> Alice 描述自己的角色做了什麼：她找到一處側門，取回一份貨物清單。主持人記下這條 Branched Timeline 的資料（所屬玩家：Alice，起點：TU14，Rewind Die：d12，Evidence：貨物清單，狀態：開啟中）。
>
> Alice 在自己的回合結束時，有 1 條尚未 Merged 的 Branched Timeline、0 個 Major Conflict 和 0 個 Minor Conflict。她的心智負荷是 `30 x 1 = 30`。GM 描述結果，接著輪到下一位玩家。

玩家開啟 Branched Timeline 時，先花費一顆 Rewind Die 並擲骰，再從選定的 Time Unit 畫出 Branched Timeline，描述這段因果重新上演時，自己的角色做了什麼。

## Rewind Dice

Time Flow 固定有 20 個 Atomic Time Unit。只要 Rewind 距離在 `1` 到 `20` 個 Time Unit 之間，任何一顆 Rewind Die 都可以用。Rewind 距離越遠，用面數越多的骰子越保險，但並非必要。

| Rewind Die | 可能擲出的點數 |
|---|---|
| d4 | 1-4 |
| d6 | 1-6 |
| d8 | 1-8 |
| d10 | 1-10 |
| d12 | 1-12 |
| d20 | 1-20 |

要開啟 Branched Timeline，先選定目標 Time Unit，從 Now 算出 Rewind 距離，再花費任一顆可用的 Rewind Die。

花費這顆骰子後，擲骰並計算 Rewind Percentage：

```text
Rewind Percentage = (Rewind Die 點數 / Rewind 距離) x 100
```

點數越高越好，因為骰出的點數必須足以涵蓋從 Now 往回走的距離。結果可以超過 `100%`；只要達到 `80%` 或更高，都算大成功。

| Rewind Percentage | 結果 |
|---:|---|
| 80% 以上 | 大成功 |
| 50% ≤ Rewind Percentage < 80% | 部分成功，但有後果 |
| 20% < Rewind Percentage < 50% | 部分失敗 |
| 20% 以下 | 大失敗 |

部分成功時，Branched Timeline 順利開啟，但要擲一顆 d10 決定負面後果。

| d10 | 負面後果 |
|---|---|
| 1 | 附近的人受到驚嚇。 |
| 2 | 當地主管機關或保全人員察覺有異。 |
| 3 | 有人追趕 Investigator。 |
| 4 | Investigator 抵達的 Time Unit 正確，地點卻不對。 |
| 5 | Investigator 抵達時和同伴分散了，或是少了一件原本應該帶在身上的工具。 |
| 6 | Branched Timeline 開啟的位置比預計的更接近 Now。從目標 Time Unit 的編號減去 Rewind Die 擲出的點數，最低減到 Time Unit 0。 |
| 7 | 第一次行動就留下看得出有人介入的證據。 |
| 8 | 第一次行動就與已知的 Main Timeline 產生 Minor Conflict。 |
| 9 | 一名重要證人見到 Investigator 後，行為有了變化。 |
| 10 | 第一次行動就與已知的 Main Timeline 產生 Major Conflict。 |

部分失敗時，行動失敗，也沒能開啟穩定的 Branched Timeline。Rewind Die 仍然花掉了，但玩家要擲一顆 d10，看看有什麼小收穫。

| d10 | 小收穫 |
|---|---|
| 1 | 從一筆相關的 Evidence 中揭露一項感官細節，但不說明這是什麼 Evidence。 |
| 2 | 確認某個指名的人物、地點、物品或團體出現在一項相關的 Fact 中。 |
| 3 | 把一筆 Evidence 標為不實、有誤導性、有人刻意放置或內容不全。 |
| 4 | 揭露一項相關的 Fact 發生在哪個 Time Unit，但不透露 Fact 的內容。 |
| 5 | 揭露目標 Fact 成立所需的一項 Condition，但不說明目前是否已經滿足。 |
| 6 | 揭露要證明或 Merge 目標 Fact，還缺哪一類 Evidence。 |
| 7 | 如果有 Time Offender 涉入，揭露一處痕跡，讓人看出對方用了什麼手法或工具、如何改變路線，或察覺了什麼。 |
| 8 | 用故事中的說法揭露先前必須發生的事：目標 Fact 要成立，誰必須先採取行動、必須先發生什麼事，或必須先有哪些物品或地點。不要透露內部使用的 Fact ID。 |
| 9 | 揭露一項衝突，說明 Investigator 如果強行開啟這次未能開啟的 Branch，會造成什麼衝突。 |
| 10 | 明確指出 Investigator 接下來可以調查的一個人物、地點、物品或紀錄。這項調查對象要與已知的 Condition、Fact、Evidence 或 Time Offender 留下的痕跡有關。 |

大失敗時，無法開啟穩定的 Branched Timeline，也不擲骰決定小收穫，Rewind Die 照樣花掉。

## Branched Timeline

Branched Timeline 是同一段因果的另一種發展。對親身經歷的角色來說，其中的 Fact 都是真的。但在這條 Branched Timeline Merge 之前，這些 Fact 在大家共有的 Main Timeline 上還不成立。

每條 Branched Timeline 都要記錄：

- 所屬玩家；
- 起始 Time Unit；
- 新增或改變的 Fact；
- 留下的 Evidence；
- 衝突；
- 狀態。

不要擦掉 Branched Timeline。這些經歷會影響角色的記憶、壓力，以及最後的分歧。

## Merge

玩家嘗試 Merge 時，主持人要檢查這條 Branched Timeline 帶來哪些改變：

- 新增了哪些 Fact；
- 哪些 Fact 不再成立；
- 哪些 Fact 的內容有了變化；
- 哪些 Condition 有了變化；
- 哪些相依關係遭到破壞；
- 哪些 Evidence 出現或消失了。

只要這條 Branched Timeline 仍能讓 Now 合乎因果，就可以把相容的改變加到 Main Timeline 上。

## 衝突

### Minor Conflict

Minor Conflict 只會改變局部或無關緊要的細節。

玩家先選定要讓哪個版本成立，再做一次百分比行動擲骰：

```text
最終結果 = 百分位 d10 原始點數 - 心智負荷
最終結果 >= 門檻 = 成功
最終結果 < 門檻 = 失敗
```

成功就採用玩家選的版本。失敗就採用另一個版本。

### Major Conflict

Major Conflict 會讓關鍵 Fact 不再成立，或讓整起謎案變得不可能發生。

Major Conflict 不能靠擲骰解決。玩家必須另創一個起因、從更早的時間點開啟一條 Branched Timeline 加以補救，或是改變情勢，讓核心 Fact 有可能再次成立。

## 心智負荷

每位玩家在自己的回合結束時，都要重新計算自己的心智負荷：

```text
心智負荷
= 回合修正值
```

回合修正值的算法如下：

```text
回合修正值
= 30 x 尚未 Merged 的 Branched Timeline 數量
+ 40 x 尚未解決的 Major Conflict 數量
+ 20 x 尚未解決的 Minor Conflict 數量
+ 其他仍生效的心智負荷懲罰
```

玩家在自己的回合結束時，必須讓心智負荷低於 `100`。只要算出的結果達到 `100` 或更高，角色就會陷入瘋狂，再也無法讓自己的認知與觀察到的 Now 保持一致。

百分比行動擲骰如果沒有另訂門檻，就採用下表：

| 難度 | 門檻 |
|---|---:|
| 非常容易 | 0 |
| 容易 | 20 |
| 普通 | 50 |
| 困難 | 70 |
| 非常困難 | 90 |
| 不可能 | 100 |

每次都要先從百分位 d10 的原始點數扣掉心智負荷，再拿最終結果和門檻比較。

尚未 Merged 的現實仍留在角色的記憶裡。尚未 Merged 的 Branched Timeline 越多，就越難讓一切前後一致。

## 快速戰鬥

所有戰鬥都以常人的能力為準。只要宣告的攻擊在故事情境中合理，就會自動命中。不用擲骰判定是否命中，只擲傷害骰。

每位 Investigator 一開始都有 10 點生命值。

| 攻擊類別 | 傷害 |
|---|---|
| 徒手 | d4 |
| 臨時武器 | d6 |
| 刀刃類或非致命武器 | d8 |
| 致命武器 | d10 |

生命值降到 0，目標就退出場景。具體後果取決於武器和故事情境，可能是昏迷、重傷、瀕死或死亡。

## 結束遊戲

出現下列任一情況，遊戲就結束：

- 謎案已解開；
- Rewind Dice 代表的 System 能量全部耗盡；
- 尚未解決的 Major Conflict 導致 Now 崩塌；
- 主持人宣布進入最終結算。

可能的結局：

- **完全收束**：謎案已解開，Now 也前後一致。
- **不完全收束**：Now 前後一致，但仍有部分真相無人知曉。
- **心理分歧**：現實穩定，但 Investigator 還記得太多不可能存在的 Branched Timeline。
- **因果斷裂**：最後的 Main Timeline 與原本的 Now 已無法前後一致。現實就此偏離起點，Investigator 原本身處的現實也隨之消失。
