# 《Causality》遊戲設計

本文是合作式因果調查桌上角色扮演遊戲《**Causality**》的規則，依據[英文版](../../docs/game-design.md)翻譯。用詞或解讀如有出入，以[法文設計參考文件](../fr/causalite-jeu-de-role.md)為準。

## 靈感來源

《Causality》的靈感來自 Aetherco/Dreamcatcher 出版的時間旅行角色扮演遊戲[《Continuum: Roleplaying in the Yet》](http://www.aetherco.com/continuum/)。

《Continuum》認真看待改變時間所帶來的後果、事件前後是否一致、悖論造成的壓力，以及玩家對自己改動的一連串事件所負的責任。這是《Causality》受它影響最深的地方。《Causality》以此為起點，改變了核心設定：Investigator 不會親身穿越時空。他們透過 System 開啟 Time Flow，將因果 Rewind，建立 Branched Timeline，再試著把前後一致的結果狀態 Merge 回 Now。

## 1. 基本概念

《**Causality**》**是合作式因果調查桌上角色扮演遊戲，供 2 至 5 名玩家和 1 名主持人（GM）一起遊玩**。

整個世界觀建立在一條規則上：

> **時間並不存在。我們感知到的是因果鏈：一連串前後一致的事件，每件事都是先前事件造成的結果**。

這些原因造就了我們現在能觀察到的狀態。就像黏性流體可以逆向流動，這一連串因果也可以倒轉，再從較早的狀態重新演進。

在遊戲的宇宙觀裡，因果源自波動形式的資訊。資訊從一個狀態傳播到下一個狀態，讓原因與結果狀態之間產生了蘊涵關係。原初奇點孕育出多個宇宙。各宇宙之間隔著不斷擴張的虛空，阻斷了所有已知的資訊交流途徑，除非日後發現反證。關於這套宇宙觀的基礎，以及宇宙與 Branched Timeline 的區別，請見[宇宙與 System](./universe-and-system.md#原初奇點與因果的誕生)。

角色是專門調查因果的調查員，稱為 **Investigator**。他們透過 **System** 開啟 **Causality Gate**，也就是以 **Main Timeline** 為中心的機率窗口。透過這道窗口可以接觸到的因果結構，就是 **Time Flow**。其中有多種可能狀態並存，各自源於不同的因果鏈。

在 Time Flow 裡，宇宙在任一 Time Unit 上的所有可能狀態都疊加在一起。Branched Timeline 採用該 Time Unit 上的其中一種可能狀態，讓 Investigator 從這裡開始改變因果的演進方向。

Investigator 可以：

- 將因果 Rewind 到較早的 Time Unit；
- 採用該 Time Unit 上的一種可能狀態；
- 建立代表另一種現實的 **Branch**，也稱為 **Branched Timeline**；
- 在這條 Branched Timeline 裡行動；
- 試著把這條 Branch **Merge** 回 Main Timeline，回到大家共有的 **Now**。

目的不是改變過去，而是找出並重建造成現況的種種原因，同時讓可觀察到的世界保持前後一致。

## 2. 核心詞彙

### Causality Gate

**Causality Gate** 是由 System 開啟並維持的窗口，中心位於 Main Timeline。透過這道窗口可以進入 **Time Flow**，其中包含 Main Timeline、可以回溯到的早期狀態，以及截至 Now 仍在運作的 Branch。

### Branch

**Branch** 是另一種現實，Investigator 可以在其中改變因果鏈。**Branch** 是 **Branched Timeline** 的簡稱，規則和遊戲輔助資料都沿用這個簡稱。**Merge** 會先檢查這條 Branch 造成的後果一路到 Now 是否前後一致，再將這些後果納入 Main Timeline。

所有語言版本都保留英文核心遊戲術語。所有文件都使用 **Main Timeline**、**Branched Timeline**、**Time Flow**、**Now**、**Time Unit**、**Atomic**、**System**、**Counter-System**、**Investigator**、**Time Offender**、**Rewind Dice**、**Rewind Percentage**、**Rewind**、**Branched** 和 **Merged**。英文版和法文版另外保留 **causality** 一詞，本譯本譯為「因果」。

### Time Flow

**Time Flow** 是由 System 開啟並維持的完整時間結構。

其中包含：

- Main Timeline；
- 所有運作中的 Branched Timeline；
- 所有可以抵達的 Time Unit；
- Now，也就是 Time Flow 目前的終點。

### Now

**Now** 是目前可以觀察到的宇宙狀態。

這個狀態源自過去的因果。遊戲開始時，Now 就是原本的現況，Investigator 必須找出它的成因，並維持這個狀態。

### Time Unit

**Time Unit** 是 Time Flow 裡有編號的狀態。

Time Flow 在現在之前固定有 20 個 Atomic Time Unit。事先準備好的因果狀態中，Time Unit 20 最早，Time Unit 1 則最接近現在。遊戲開始時，Now 是 Time Unit 0。

每個 Time Unit 都是 **Atomic**，不可再分。Investigator 不可以 Rewind 到某個 Time Unit 內的某段時間，也不可以選擇兩個 Time Unit 之間的時間點，或把一個 Time Unit 拆成更小的單位來玩。只有劇本採用的時間尺度會改變。

### Main Timeline

**Main Timeline** 是大家共有、目前可以觀察到的時間線。等到 System 再也無法維持 Time Flow，只有這條時間線會繼續存在。

### Branched Timeline

**Branched Timeline** 從某個 Time Unit 上的一種可能狀態出發，讓因果沿著另一條路徑演進。

它在 Time Flow 的某個 Time Unit 上分出，成為 **Branched**，之後再嘗試於 Now 併回，成為 **Merged**。

### 狀態

**狀態**是指可以觀察到的世界樣貌。

遊戲中，因果圖上的每個 Time Unit 都代表一種狀態。

### 因果

某個元素、行動或事實使一種狀態轉變為另一種狀態，這就是**因果關係**。一連串因果關係構成因果鏈。

```text
狀態 A -> 因果 -> 狀態 B
```

### 過去

過去是造就 Now 的所有原因。

### 現在

現在就是 Now：Investigator 目前唯一可以觀察到的狀態。

這個狀態不是誰選出來的，也不一定已經穩定下來。它只是觀察者能感知到的結果狀態。

### 未來

未來由尚未發生的原因構成。

未來無從探索。Investigator 只能探索已經存在的原因，或將過去的因果 Rewind。

### 疊加狀態

System 開啟 Time Flow 後，會在每個可以抵達的 Time Unit 上，讓多種**可能狀態疊加在一起**。

這些狀態來自不同的因果鏈。疊加在一起的不是原因本身，而是這些原因造成的各種可能狀態。

### 結果狀態

Time Flow 關閉後，只剩下一種可以觀察到的狀態：Main Timeline 上的**結果狀態**。

## 3. System

**System** 是一套複雜的科學裝置，結合了**量子電腦**的運算能力與**微型黑洞**的質量和能量特性。

在遊戲設定中，尖端研究以**廣義因果定理**取代了時間這個要素，將量子力學與時空統合起來。這套理論的應用讓 System 和 Causality Gate 得以實現。

Rewind Dice 代表 System 的**暗能量膠囊**。依照現行規則，嘗試開啟 Branch 所需的能量來自花費的 Rewind Dice。百分位 d10 和傷害擲骰仍然只用來判定結果，不消耗膠囊。

[宇宙與 System 的基本設定](./universe-and-system.md)進一步介紹了這段起源，以及作為視覺參考的庫埃特流槽。

System 可以：

- 開啟 Causality Gate，也就是以 Main Timeline 為中心的機率窗口，讓 Investigator 進入 Time Flow；
- 將因果 Rewind 到選定的 Time Unit；
- 將 Investigator 送入該 Time Unit 上的一種可能狀態；
- 讓多條因果各異的 Branched Timeline 同時運作；
- 顯示已知的 Time Flow；
- 比較 Branched Timeline 與 Main Timeline；
- 在 Merge 過程中，讓因果重新朝 Now 演進；
- 偵測衝突；
- 在最終結算時計算還有哪些差異。

System 不會把角色本人送回過去。它用有限的能量讓 Time Flow 保持開啟，將因果 Rewind 到指定的 Time Unit，並維持原本無法觀察到的可能狀態。

Investigator 開啟 Branched Timeline 後，System 會在目標 Time Unit 上選出一種可能狀態。Investigator 從這個狀態開始，改變因果接下來朝 Now 演進的過程。

## 4. Investigator 戒指

每名 Investigator 都有一枚與 System 連線的戒指。

透過戒指，Investigator 可以：

- 查閱已知的因果圖；
- 得知其他 Investigator 的位置；
- 查看運作中的 Branched Timeline；
- 彼此通訊；
- 辨認 Main Timeline 上已確認的 Fact；
- 追蹤衝突和 Merge 的情形；
- 查看 System 剩餘的能量和可用的 Rewind Dice；
- 追蹤心智負荷（Mental Load）。

有了戒指，就能解釋為什麼所有玩家都看得到共用圖板的全貌。

## 5. 現實的三個層次

### 主持人的隱藏結構

主持人會另外準備一條**隱藏時間線**和相應的因果結構，與玩家看得見的 Main Timeline 分開。主持人的時間線收錄了整起案件的完整年表，供主持人查考。玩家只能得知主持人揭露的事實和線索。這條時間線包含：

- 事先準備好的 Fact；
- 這些 Fact 成立所需的 Condition；
- 因果關係；
- Fact 產生的 Evidence；
- 尚未發現的元素。

這套結構呈現了謎團和背後隱藏的因果邏輯，與大家看得見的 Main Timeline 是兩回事。

### 共有的 Main Timeline

**Main Timeline** 是所有玩家共有、目前可以觀察到的狀態。它放在桌子中央，例如可以畫在白板上。

在現在之前，這條時間線固定有 20 個 Atomic Time Unit，另外還有 Now 標記：

- Time Unit 20 是事先準備好的因果狀態中最早的一個；
- Time Unit 1 是事先準備好的因果狀態中最接近現在的一個；
- Now 是 Time Unit 0；
- 每個 Time Unit 都是 Atomic；
- 實際涵蓋的時間長短視劇本而定。20 個 Time Unit 可以代表一天、十年或好幾個世紀。

Main Timeline 上寫下的一切，在目前共有的狀態中都是真的。

Fact 有兩種來源：

- 主持人揭露並寫下的 Fact；
- 玩家創造、在 Merge 成功後納入的 Fact。

即使 Fact 已經寫在 Main Timeline 上，日後仍然可以從較早的時間點開啟 Branched Timeline，再透過一次新的 Merge 加以改變。

### Branched Timeline

**Branched Timeline** 是由 System 暫時維持的另一種因果狀態。

它代表一項尚未確定要納入 Main Timeline 的改動。

對親身經歷的角色來說，Branched Timeline 裡的 Fact 都是真的，但不會自動成為大家共有的 Fact。必須先把這些 Fact Merge 回去。

## 6. 主持人的準備工作

### 因果圖

主持人準備一條有 20 個 Time Unit 的 Main Timeline，把重要的 Fact 放在對應的 Time Unit 上。

Evidence 可以放在產生或發現它的時間點。

### Causal Table

主持人準備一張如下所示的表格：

| ID | Condition | Fact | Evidence |
|---|---|---|---|
| F01 | 炸彈在現場，且引爆器運作正常 | 實驗室爆炸 | 報導、殘骸、目擊者陳述 |
| F02 | F01 成立，且官方展開調查 | 警方展開調查 | 警方卷宗 |
| F03 | Alice 掌握正確密碼 | Alice 成功拆彈 | 完好無損的炸彈、Alice 的日記 |

### Condition

Condition 說明一項 Fact 要成立，哪些條件必須為真。

Condition 主要分為兩種。

**基本條件**描述世界的狀態：

- 門開著；
- 炸彈在現場；
- Alice 掌握密碼；
- 實驗室裡有人。

**相依條件**把一項 Fact 和另一項 Fact 連起來：

- F02 必須在 F01 成立的前提下才能成立；
- 研究人員還活著，報告才可以發表；
- 證人必須親眼目睹事件，才能提供這份證詞。

以圖形表示時：

- 節點代表 Fact；
- 邊代表 Fact 之間的相依關係；
- 基本條件可以附在節點或關係上；
- 每項 Fact 都有一份 Evidence 清單。

### Fact

Fact 是在某種狀態下發生的事：

- 發生爆炸；
- Alice 打開保險箱；
- 一名目擊者失蹤；
- 一份報告發表了。

不必為後果另設一類。一項 Fact 可以成為後續 Fact 的 Condition。

### Evidence

Evidence 是 Fact 留下、可以觀察到的痕跡：

- 一張照片；
- 一篇報紙報導；
- 一件物品；
- 一份檔案；
- 一份目擊者陳述；
- 殘骸；
- 一段錄音；
- 一道疤痕；
- 一段記憶。

玩家透過 Evidence 發掘隱藏的真相，也可以透過自己的行動創造新的 Evidence。

## 7. 遊戲開始

遊戲從 Now 開始，以 Time Unit 0 表示。

遊戲開始時：

- 還沒有任何 Branched Timeline；
- 看得見的 Main Timeline 上還有部分空白；
- 主持人交給玩家一份初始案件卷宗；
- 卷宗裡有好幾項 Evidence；
- 這些 Evidence 揭露了部分 Fact，或指出它們在 Main Timeline 上的位置。

初始案件卷宗可以包含照片、報紙報導、物品、目擊者陳述、報告、錄音，以及彼此矛盾的 Evidence。

主持人只把已確認的 Fact 寫在 Main Timeline 上，單純的假設不寫。

在 Branched Timeline 裡創造的暫時性 Fact，可以寫在該條 Branched Timeline 上。

## 8. System 能量與 Rewind Dice

System 的能量有限。**Rewind Dice 代表用來驅動 System 的暗能量膠囊**。每次嘗試開啟 Branch 都會消耗一顆膠囊。膠囊用完後，System 就再也無法維持 Causality Gate，通往 Time Flow 的入口也會關閉。

每顆 Rewind Die 都能讓因果倒轉，精準回到宇宙在 Time Flow 某個 Time Unit 上的特定狀態。花費一顆 Rewind Die，就可以嘗試開啟 Branched Timeline，讓過去或長或短的一段因果重新演進。

實際遊玩時，每名 Investigator 都分到一套標準的《龍與地下城》骰子：d4、d6、d8、d10、百分位 d10、d12 和 d20。d4、d6、d8、d10、d12 和 d20 用作 Rewind Dice。百分位 d10 用於百分比行動擲骰。d4、d6、d8 和 d10 用於傷害擲骰。

### Rewind Dice

Time Flow 固定有 **20 個 Atomic Time Unit**。從 `1` 到 `20` 個 Time Unit 的任何 Rewind 距離，都可以使用任一顆 Rewind Die。骰子有幾面，不影響你能不能嘗試 Rewind，但會透過 Rewind Percentage 公式影響成功機率。

| Rewind Die | 可能擲出的點數 |
|---|---|
| d4 | 1-4 |
| d6 | 1-6 |
| d8 | 1-8 |
| d10 | 1-10 |
| d12 | 1-12 |
| d20 | 1-20 |

要開啟 Branched Timeline，玩家先選定目標 Time Unit，算出從 Now 出發的 Rewind 距離，再花費任一顆可用的 Rewind Die。由於 Now 是 Time Unit 0，目標 Time Unit 的編號就是 Rewind 距離。

範例：從位於 Time Unit 0 的 Now 出發，要在 Time Unit 2 開啟 Branched Timeline，就必須 Rewind 2 個 Time Unit。玩家可以花費一顆 d4、d6、d8、d10、d12 或 d20。就算只剩下 d20，玩家也可以花費這顆骰子來 Rewind 2 個 Time Unit。

範例：從位於 Time Unit 0 的 Now 出發，要在 Time Unit 19 開啟 Branched Timeline，就必須 Rewind 19 個 Time Unit。玩家仍然可以花費一顆 d4，但怎麼擲都達不到 `50%`，所以無法在這麼遠的距離開啟穩定的 Branched Timeline。用 d20 就穩妥得多，因為擲出高點數就可以達到 `80%` 以上。

### 開啟 Branched Timeline 的擲骰

玩家選好並花費一顆 Rewind Die 後，擲出這顆骰子，再將擲出的點數與實際 Rewind 距離相比。

```text
Rewind Percentage = (Rewind Die 點數 / Rewind 距離) x 100
```

擲出的點數越高越好，因為點數必須足以涵蓋從 Now 往回走的距離。計算結果可以超過 `100%`；只要達到 `80%` 以上，一律算大成功。

| Rewind Percentage | 結果 |
|---:|---|
| 80% 以上 | 大成功 |
| 50% ≤ Rewind Percentage < 80% | 部分成功，但會帶來一項後果 |
| 20% < Rewind Percentage < 50% | 部分失敗 |
| 20% 以下 | 大失敗 |

範例：從位於 Time Unit 0 的 Now 回到 Time Unit 2，Rewind 距離是 `2`。用 d4 擲出 `1`，算出來是 `50%`，為部分成功。用 d4 擲出 `2`、`3` 或 `4`，算出來至少有 `100%`，為大成功。

例：從 Time Unit 0 的 Now 回到 Time Unit 19，Rewind 距離是 `19`。用 d20 擲出 `16` 到 `20`，就能得到至少 `80%`，算是大成功。擲出 `10` 到 `15` 是部分成功。擲出 `4` 到 `9` 是部分失敗。擲出 `1` 到 `3` 是大失敗。

### 部分成功的後果

[法文版設計筆記](../fr/notes-de-conception.md)和[法文版快速入門](../fr/quickstart.md)也收錄了完整的後果表。

擲骰開啟 Branched Timeline 得到部分成功，Branched Timeline 就會開啟，但玩家要擲一顆 d10 查下表。

| d10 | 負面後果 |
|---|---|
| 1 | **旁人受驚**：附近的人驚慌失措、逃跑、尖叫、呼救，或拒絕配合。 |
| 2 | **引人注意**：當地政府機關、警衛、目擊者或保全系統察覺 Investigator 在場，開始有所反應。 |
| 3 | **遭到追捕**：Branched Timeline 一開始，當地執法人員、保全人員或其他地方勢力就展開追捕，要抓到 Investigator。 |
| 4 | **進入點錯誤**：Investigator 抵達的 Time Unit 沒錯，地點卻不對。Investigator 必須趕到相關事件的現場。 |
| 5 | **落單或準備不足**：Investigator 抵達時與同伴失散、無法立即取得預期能用的工具或物品，或無法立即聯絡上預期能找到的人。 |
| 6 | **更接近 Now**：Branched Timeline 的開啟時間比原定時間更接近 Now。起始 Time Unit 的編號減去 Rewind Die 擲出的點數，最低減到 Time Unit 0。 |
| 7 | **留下明顯痕跡**：Investigator 的第一次行動留下了介入的證據。這可能讓 Merge 變得更棘手。 |
| 8 | **Minor Conflict**：Investigator 的第一次行動與已知的 Main Timeline 產生 Minor Conflict。 |
| 9 | **目擊者改變行為**：一名重要目擊者看見 Investigator 採取行動，因此在這條 Branched Timeline 裡改變了行為。 |
| 10 | **Major Conflict**：Investigator 的第一次行動與已知的 Main Timeline 產生 Major Conflict。必須創造出能修正衝突的成因，才可以 Merge。 |

### 部分失敗的收穫

擲骰開啟 Branched Timeline 得到部分失敗，行動就會失敗，也不會開啟穩定的 Branched Timeline。玩家仍然花費了這顆 Rewind Die，但要擲一顆 d10 查下表，得到一點小收穫。

| d10 | 小收穫 |
|---|---|
| 1 | **Evidence 的感官細節**：透露一筆相關 Evidence 中能用感官察覺的細節，只說一項，不點明是哪筆 Evidence。 |
| 2 | **確認 Fact 涉及的對象**：確認某個指名的人物、地點、物品或團體出現在一項相關 Fact 中。 |
| 3 | **標記 Evidence 狀態**：將一筆 Evidence 標記為不實、易生誤導、刻意布置或不完整。 |
| 4 | **找出 Fact 所在的 Time Unit**：透露一項相關 Fact 發生在哪個 Time Unit，但不透露 Fact 的內容。 |
| 5 | **揭露 Condition**：透露目標 Fact 所需的一項 Condition，但不說明目前是否已經滿足。 |
| 6 | **缺少的 Evidence 類型**：透露要證明或 Merge 目標 Fact，還缺哪一類 Evidence，只說一類。 |
| 7 | **Time Offender 的痕跡**：如果有 Time Offender 涉入，透露一處痕跡，讓玩家看出對方用了什麼手法或工具、怎麼改變路線，或察覺了什麼。 |
| 8 | **相依關係的線索**：從故事中的具體情況說明，目標 Fact 要成立，先前必須發生什麼事：誰必須採取行動、什麼事必須發生，或什麼物品或地點必須存在。不要透露內部使用的 Fact ID。 |
| 9 | **預見衝突**：透露 Investigator 如果硬要開啟這次沒能開啟的 Branch，會產生什麼衝突，只說一項。 |
| 10 | **立即可追查的線索**：指出 Investigator 接下來可以調查的具體人物、地點、物品或紀錄，只說一項。這項線索要與已知的 Condition、Fact、Evidence 或 Time Offender 的痕跡有關。 |

### 大失敗

擲骰開啟 Branched Timeline 得到大失敗，就不會開啟穩定的 Branched Timeline，也不擲骰決定小收穫。這顆 Rewind Die 仍然花掉了。

### 資源有限

只要 Time Flow 還開著，花掉的 Rewind Dice 就無法恢復，除非有特定規則允許。

所有 Investigator 都花完自己的 Rewind Dice 後：

- System 再也無法維持 Time Flow；
- 無法再進入不可觀測的狀態；
- 無法再觀測其他可能的狀態；
- 只剩下 Main Timeline 繼續存在；
- 開始最終結算。

這項限制就是遊戲中左右策略的倒數計時。

## 9. 回合流程

每個回合，主持人和玩家都依照同一套流程進行。

1. **主持人描述情況**。說明角色察覺到什麼，揭露目前可以取得的線索，並把決定公開的事實加到相關時間線上。隱藏的年表和尚未發現的事實仍然只有主持人知道。
2. **玩家決定角色要做什麼**。行動分為三類：
   - **從 Now 跳回過去**：選擇一個 Time Unit，花費一顆 Rewind Die，嘗試開啟 Branched Timeline。
   - **嘗試朝 Now 的方向 Merge**：把一條 Branched Timeline 造成的後果納入 Main Timeline。
   - **一般行動**：角色所在的時間和地點，只要人類做得到的事都可以做，例如觀察、移動、詢問他人、尋找線索、嘗試解決衝突等。
3. **主持人判定結果**。視需要套用規則，描述行動的後果，以及角色現在能察覺到的一切，再更新相關時間線和線索。
4. **結束回合**。重新計算本回合行動角色的心智負荷，再輪到下一位玩家。

請參閱[快速入門的回合流程圖](./quickstart.md#回合流程)。

玩家在一條 Branched Timeline 裡可以採取多少次敘事行動，不一定有上限。主要的限制在於，展開和維持因果探索都需要能量。

即使玩家分處不同的 Branched Timeline，也可以輪流敘事，免得有人等太久。

## 10. 建立 Branched Timeline

建立 Branched Timeline 的步驟如下：

1. 玩家選擇一個已知或可以進入的 Time Unit；
2. 玩家計算從 Now 到目標 Time Unit 的 Rewind 距離；
3. 玩家從可用的 Rewind Dice 中任選一顆花費；
4. 玩家擲出這顆 Rewind Die，計算 Rewind Percentage；
5. 玩家套用開啟 Branched Timeline 的擲骰結果；
6. System 把因果 Rewind 到該 Time Unit；
7. 如果開啟成功，Branched Timeline 就在選定的 Time Unit 成為 Branched；
8. 角色進入這次因果運作的過程；
9. 角色採取行動；
10. 主持人判定產生了哪些 Fact 和 Evidence。

### 局部一致性

在一條 Branched Timeline 裡遊玩期間，主持人要維持**局部一致性**。

主持人判定：

- 該狀態下有哪些事物存在；
- 哪些 Condition 已經滿足；
- 哪些 Fact 可能發生；
- 哪些影響可以察覺；
- 產生了哪些 Evidence。

Branched Timeline 可能會偏離 Main Timeline。出現分歧不代表立刻失敗，探索的目的正是要找出這些分歧。

## 11. Branched Timeline 的優先順序

各條 Branched Timeline 依照成為 Branched 的 Time Unit 排定先後順序。

在 Time Unit 6 開啟的 Branched Timeline，可以改變另一條在 Time Unit 5 開啟的 Branched Timeline 裡某項行動的條件。因為 Now 是 Time Unit 0，所以 Time Unit 的編號越大，時間越早。

例：

1. Alice 在 Time Unit 5 開啟一條 Branched Timeline。
2. 她從保險箱裡取出一組密碼，要用來解除炸彈。
3. 接著，另一名 Investigator 在 Time Unit 6 開啟一條 Branched Timeline。
4. 這名 Investigator 把保險箱裡的紙換成寫著假密碼的紙。
5. 因果重新推演後，Alice 這次拿到的是假密碼。
6. 炸彈就可以照目前 Main Timeline 的要求爆炸。

在較早的時間分出 Branch，可以改變後續 Fact 或後續 Branched Timeline 的 Condition。

## 12. Merge

**Merge** 就是嘗試把一條 Branched Timeline 裡的 Fact 納入 Main Timeline。

一條 Branched Timeline 在某個 Time Unit 成為 Branched，在 Now 成為 Merged。

從故事的角度來看，System 會：

1. 取得 Branched Timeline 裡產生的變動；
2. 從起始 Time Unit 重新推演因果；
3. 依序重新計算後續各個狀態；
4. 比較結果狀態與目前的 Main Timeline；
5. 找出不相容之處；
6. 納入相容的變動。

Merge 一律朝 Now 的方向推進，也就是回到 Main Timeline 的最後一個 Time Unit。

這不是前往未來。System 只是讓因果重新運作，一直推演到 Now。

## 13. Merge 分析

Merge 時，主持人不必逐一比對所有敘事行動。

主持人主要比對：

- 新增的 Fact；
- 刪除的 Fact；
- 改動過的 Fact；
- 改動過的 Condition；
- 不再成立的因果相依關係；
- 必須出現或消失的 Evidence。

### 因果傳遞

如果某項 Fact 的 Condition 不再滿足：

1. 這項 Fact 就不再相容；
2. 相關 Evidence 可能消失；
3. 必須檢查依賴這項 Fact 的其他 Fact；
4. 衝突可能沿著因果鏈傳遞下去。

## 14. Major Conflict

如果 Branched Timeline 裡的變動與主持人預先安排的 Fact 或因果結構矛盾，或讓謎團中不可或缺的要素無法成立，就構成 **Major Conflict**。

Major Conflict：

- 會阻止 Merge；
- 不能單憑選擇就推翻；
- 不能靠擲骰解決；
- 需要額外採取行動來改變因果；
- 必須在目前的 Branched Timeline 裡處理，或另開一條 Branched Timeline 加以修正。

例：

Main Timeline 裡有這項 Fact：

```text
Time Unit 4：實驗室爆炸。
```

Alice 在自己的 Branched Timeline 裡解除了炸彈。

必須先創造出另一個與既有 Fact 相容的爆炸成因，這條 Branched Timeline 才可以 Merge。

Investigator 可以在更早的時間開啟一條 Branched Timeline，採取以下行動：

- 換掉 Alice 會拿到的密碼；
- 多放一枚炸彈；
- 阻止 Alice 靠近保險箱；
- 用其他方式引發爆炸。

只要既定 Fact 在因果上重新有可能發生，Major Conflict 就會消失。

## 15. Minor Conflict

如果兩項 Fact 互相牴觸，但都與劇本的基本結構相容，就構成 **Minor Conflict**，例如：

- 玩家開啟的兩條 Branched Timeline 都改動了同一個 Time Unit；
- 不影響劇本結構的事件有兩種可能的版本；
- 局部變動不會動搖主持人的核心 Causal Table。

遇到 Minor Conflict，玩家選擇要讓哪個版本生效：

- 保留 Branched Timeline 的版本；
- 保留目前 Main Timeline 的版本。

接著，玩家做一次百分比行動擲骰。

擲骰成功，就採用玩家選擇的版本。擲骰失敗，就採用另一個版本。

如果兩條 Branched Timeline 涉及同一個 Time Unit，或改動了同一項 Fact，通常只構成 Minor Conflict，除非不相容之處影響到支撐謎團結構的 Fact。

## 16. 心智負荷

每個玩家角色都有**心智負荷**。

角色經歷過的 Branch 尚未整合，衝突尚未解決，還得設法讓互相矛盾的事物同時說得通。這些都會造成認知負擔和精神壓力，心智負荷就代表這份負擔與壓力。即使其他現實與大家共有的 Now 不同，角色仍然記得那些經歷。這些記憶不斷累積，可能讓 Investigator 陷入瘋狂。

人類 Investigator 預設以**心智負荷 0** 開始遊戲。

心智負荷達到 `100`，角色就會陷入瘋狂，再也無法讓自己對可觀測的 Now 保有前後一致的認知。

每位玩家的回合結束時，都要重新計算該玩家角色的心智負荷：

```text
心智負荷
= 回合修正值
```

回合修正值依角色目前承受的因果負擔計算：

```text
回合修正值
= 30 x 該角色尚未 Merged 的 Branched Timeline 數量
+ 40 x 該角色尚未解決的 Major Conflict 數量
+ 20 x 該角色尚未解決的 Minor Conflict 數量
+ 其他仍然生效的心智負荷懲罰
```

除非規則或行動後果另有說明，否則只有角色自己尚未 Merged 的 Branched Timeline 和尚未解決的衝突，才會直接增加這項修正值。

玩家每次都必須在自己的回合結束時，讓心智負荷保持在 `100` 以下。如果算出來的心智負荷達到 `100` 或更高，角色就會陷入瘋狂，再也無法讓自己對可觀測的 Now 保有前後一致的認知。

例：

Alice 的起始心智負荷是 0。她有 1 條尚未 Merged 的 Branched Timeline、1 項尚未解決的 Major Conflict，以及 1 項尚未解決的 Minor Conflict。

```text
回合修正值 = (1 x 30) + (1 x 40) + (1 x 20) = 90
心智負荷 = 90
```

### 百分比行動擲骰

玩家以百分比行動擲骰嘗試行動時，要擲一顆百分位 d10。骰面上的數字以十為單位：

```text
00, 10, 20, 30, 40, 50, 60, 70, 80, 90
```

`00` 這一面算 `0`，不是 `100`。

從擲出的原始點數扣掉心智負荷：

```text
最終結果 = 百分位 d10 的原始點數 - 心智負荷
```

門檻取決於行動、難度，或要求擲骰的規則。最終結果大於或等於門檻，擲骰就成功。低於門檻，擲骰就失敗。

```text
最終結果 >= 門檻：成功
最終結果 < 門檻：失敗
```

以心智負荷 30、門檻 50 為例：

```text
原始點數 = 80
最終結果 = 80 - 30 = 50
```

擲骰成功。

### 難度

如果百分比行動擲骰沒有另訂門檻，就採用下表的門檻：

| 難度 | 門檻 |
|---|---:|
| 非常容易 | 0 |
| 容易 | 20 |
| 普通 | 50 |
| 困難 | 70 |
| 非常困難 | 90 |
| 不可能 | 100 |

### 心智負荷上限

心智負荷達到 `100` 或更高，角色就會陷入瘋狂。在同桌眾人處理好這個狀態之前，角色通常不能嘗試行動擲骰。

這可能代表：

- 無法分辨可觀測的狀態和其他分歧狀態；
- 陷入瘋狂；
- Merge 時無法指定哪個版本生效。

瘋狂的具體處理方式尚待訂定。

## 17. 常人的能力與快速戰鬥

這份實用規則速查依循[法文版快速入門](../fr/quickstart.md#combat-rapide)和[法文版設計筆記](../fr/notes-de-conception.md#combat-simplifie)。

所有 Investigator 預設都具備一般人的能力。戰鬥並非遊戲的核心挑戰，因此預設不採用複雜的戰術戰鬥規則。發生暴力衝突時，應該迅速判定結果，把注意力帶回調查、因果圖和行動的後果。

每名 Investigator 在遊戲開始時都有：

- **10 點生命值**；
- 一般人的體能限制，除非劇本另有說明。

### 攻擊判定

只要宣告攻擊，而且依故事情境說得通，攻擊就會自動命中。不必擲骰判定是否命中。

攻擊者只擲武器類別對應的傷害骰。

| 攻擊類別 | 傷害骰 | 例子 |
|---|---|---|
| 徒手 | d4 | 拳打、腳踢、推人撞牆 |
| 臨時武器 | d6 | 椅子、瓶子、工具、厚重的書 |
| 刀刃或非致命武器 | d8 | 刀子、警棍、電擊槍、須受過訓練才能使用的制伏器具 |
| 致命武器 | d10 | 槍械、近距離爆炸物、足以致命的工業環境危害 |

從生命值扣掉傷害。

生命值降到 0，目標就退出場景。故事中會有什麼後果，取決於使用的武器和攻擊者的意圖：

- 徒手攻擊或非致命武力可能讓目標昏迷或失去行動能力；
- 刀刃和致命武器可能讓目標瀕死或當場死亡；
- 主持人應該把結果化為時間線或 Branched Timeline 上的 Fact 和 Evidence。

## 18. 尚未 Merged 的 Branched Timeline 與心理分歧

任何一條 Branched Timeline 都不會就此抹去，也不會遭人遺忘。

所有 Branched Timeline 都要保留在圖上，直到遊戲結束，讓大家一直看得到。

一條 Branched Timeline 可能處於以下狀態：

- 開啟中；
- 等待 Merge；
- 已 Merged；
- 尚未 Merged；
- 因衝突而無法 Merge。

尚未 Merged 的 Branched Timeline 仍是角色親身經歷過的現實，卻不屬於大家共有的狀態。

角色仍然記得那些與可觀測世界不符的 Fact。這種分歧正是心理狀況惡化的根源。

## 19. 最終結算

Time Flow 耗盡 Rewind Dice 所代表的全部 System 能量後：

1. System 再也無法維持機率窗口；
2. 再也感知不到各種可能狀態的疊加；
3. 代表其他可能性的 Branched Timeline 關閉；
4. 結果狀態成為唯一可以觀察到的狀態；
5. 計算每個角色的分歧；
6. 套用心理上的後果；
7. 評估調查成果。

Investigator 仍然記得自己在未 Merged 的 Branched Timeline 裡親身經歷的 Fact。

有分歧的 Fact 有多少、分量有多重，都可能使角色在最終結算時額外增加心智負荷，或決定角色是否精神崩潰。最終計分的具體標準還有待訂定。

關於最終的 Now 和原本的 Now 有什麼不同，請見下方的勝利條件和[法文版設計筆記](../fr/notes-de-conception.md)。

## 20. 勝利條件與結局

### 完全收束

- 案件已經查清。
- 構成 Now 所需的各項原因前後一致。
- 結果狀態符合預期的現在。
- 所有 Investigator 的心理狀態都還保有足夠的連續性。
- 沒有留下任何分歧，或剩下的分歧還在可以承受的範圍內。

這是最好的結局。

### 不完全收束

- 仍然可以觀察到前後一致的狀態。
- 案件還有一部分沒查清。
- 有些 Branched Timeline 或衝突還沒弄清楚。

### 心理分歧

- 結果狀態前後一致。
- 至少有一名 Investigator 記得太多如今已經觀察不到的狀態。
- 這些 Investigator 的心智負荷達到 `100`，或是精神崩潰。

### 因果斷裂

- 玩家沒能讓結果狀態前後一致。
- Time Flow 關閉時，仍有 Major Conflict 尚未解決。
- 剩下的原因已經無法解釋現在。
- Investigator 或初始狀態中的某些要素可能會消失。

## 21. 桌面配置

### 桌面中央的 Main Timeline

把大家都看得見的 Main Timeline 畫在桌面中央。主持人親自把揭露的要素寫在線上靠自己這一側，對準各項要素所屬的 Time Unit。玩家則在自己這一側寫下自己確立、發現或修改的要素。玩家也在自己這一側畫出 Branch 並加上註記。建議主持人和每位玩家各用不同顏色的筆，方便辨認誰在何時何地做了什麼。除了顏色，也可以加上姓名縮寫，讓圖板更容易看懂。請見[快速入門的圖板示意圖](./quickstart.md#共用一條時間線分兩側記錄)。

**桌面準備**（**依第一次試玩的經驗**）。用可以書寫的紙，最好把兩張橫放的 A4 紙在 TU10 處接起來，或是用一張大紙。在線的兩側朝相反方向標出每個 Time Unit，讓大家坐在自己的位子上都能看清楚同一個 Time Unit。兩側都要留空間寫字、畫圖。

- 主持人用一般的鉛筆，在對應的 TU 記下自己揭露的事實和線索。隱藏時間線另外畫在一張紙上，放在玩家看不到的地方。
- 每位玩家選一種主色，在 Branch 的起點寫上自己的姓名縮寫。也可以搭配其他顏色（例如同一位玩家用藍色和黃色），只要每條 Branch 都有 ID，圖例也標示清楚就好。紅、藍、黃和鉛筆的灰色在規則上都沒有特殊意義。
- 從選定的 TU 朝 Now 畫出 Branch，把這條 Branch 上的事件、線索和介入都記在上面。就算 Branch 還開著或嘗試失敗，也要保留畫下來的痕跡。等主持人確認 Merge 後，才把 Branch 上的 Fact 轉記到 Main Timeline。
- 在共用圖板上，要區分假設和已確認的事實。玩家覺得有用的話，可以自行做調查筆記或列出線索清單。遊戲系統不要求正式登記證據。角色的資源、隨身物品和傷勢都記在角色卡上。

快速入門 PDF 附有可以列印的空白圖板（共用的 Main Timeline 和主持人的隱藏時間線各兩張），也有個人隨身物品欄和自由筆記區。用來追蹤進度的記號和符號只是遊戲輔助工具，不是新規則。

```text
TU20 -- TU19 -- TU18 -- ... -- TU02 -- TU01 -- TU00 / Now
最早                                        最晚     現在
```

主持人寫下已經成立且可以觀察到的 Fact。

### Branched Timeline

玩家在 Main Timeline 靠自己這一側畫出 Branched Timeline，沿用所屬玩家的顏色。

```text
Main：     TU20 -- TU19 -- TU18 -- ... -- TU02 -- TU01 -- TU00 / Now
                      \
Branch A：             A1 -- A2 -- A3 -- Merge 到 Now
                                  \
Branch B：                         B1 -- B2 -- Merge 到 Now
```

絕不擦掉 Branched Timeline。這些時間線是：

- 這場遊戲的共同記憶；
- 歷次嘗試的紀錄；
- 親身經歷過的現實所留下的痕跡；
- 計算分歧的依據。

每條 Branched Timeline 都應該標明：

- 所屬玩家；
- 起始 Time Unit；
- 新增或修改的 Fact；
- 衝突；
- 目前狀態；
- 能量花費；
- Merge 點（如有）。

## 22. 主持人的職責

主持人負責：

- 準備 Causal Table；
- 準備 Fact 關聯圖；
- 安排初始 Evidence 的位置；
- 保密尚未公開的資訊；
- 揭露調查發現的 Fact；
- 把確認成立的 Fact 寫在 Main Timeline 上；
- 評估 Branched Timeline 局部是否前後一致；
- 發生戰鬥時，結算傷害與傷勢，將兩者列為 Fact；
- 把行動轉化為 Fact；
- 判定會留下哪些 Evidence；
- 分析 Merge；
- 辨認 Major Conflict 和 Minor Conflict；
- 沿著因果關係推演修改帶來的影響；
- 讓桌面上的紀錄清楚易讀。

主持人不應該事事都靠臨場發揮，也不應該把一切都模擬出來。重點是支撐整體因果結構的 Fact，以及這些 Fact 成立的 Condition。

### Time Offender

本節參考[法文版主持人指南](../fr/guide-maitre-de-jeu.md#jouer-les-time-offenders)，補充法文版設計詞彙表的內容。

**Time Offender** 是由主持人操控的非玩家角色，是 Investigator 的對手。

Time Offender 至少有一項目標與玩家相牴觸。他們可能試圖保住一條因果已經斷裂的 Main Timeline、創造出有分歧的 Now、隱藏關鍵 Fact、銷毀 Evidence，或把尚未解決的衝突強加給 Investigator。也可能趕在 Investigator 完成合乎因果的 Merge 之前，耗盡 System 的能量。

Time Offender 使用的 **System** 和 Investigator 使用的 System 運作方式完全相同。遊戲桌上通常把對手的 System 稱為 **Counter-System**，方便區分 Time Offender 和 Investigator 各自採取的行動。

Counter-System 可以開啟並維持 Time Flow、花費有限的能量、讓因果 Rewind、建立 Branched Timeline，並測試其他可能的因果狀態。為了達成 Time Offender 的目標，Counter-System 也會試圖保護或 Merge 前後一致的 Now。除非劇本另訂特殊規則，否則 Counter-System 和 Investigator 的 System 受到相同的限制。

劇本可以有以下安排：

- 沒有 Time Offender；
- 有一名 Time Offender；
- 有幾名彼此合作的 Time Offender；
- 有幾名 Time Offender 彼此競爭、互相背叛，或各自追求彼此無法相容的 Now。

Time Offender 並非天生就無所不知。主持人應該記下每名 Time Offender 知道什麼、想要什麼、可以動用哪些資源，以及已經認出哪些 Investigator。如果有幾名 Time Offender 在行動，即使他們暫時合作，也要分別記錄各自的目標。

劇本裡有 Time Offender 的話，主持人應該在隱藏的因果結構中訂明：

- Time Offender 的目標；
- 他們可以動用的 Counter-System 資源；
- 他們想保護、創造、隱藏或摧毀的 Fact；
- 他們的計畫需要哪些 Condition 或相依關係；
- 哪些 Evidence 可以揭露他們的存在、手法、工具、路線變化或知情程度；
- 他們受到哪些限制，讓對手能給桌上的玩家壓力，卻不至於取代遊戲規則。

Time Offender 的行動遵循一般遊戲架構：Fact、Condition、Evidence、Branched Timeline、衝突、心智負荷帶來的壓力，以及劇本規則。除非劇本明訂特殊規則，否則他們不能跳過 Rewind Dice、Merge 檢查、傷害或心智負荷的規則，也不能超出 Time Flow 的限制。

## 23. 玩家的職責

玩家負責：

- 研究 Evidence；
- 還原 Fact；
- 選擇起點；
- 透過 Rewind Dice 花費 System 能量；
- 在 Branched Timeline 裡行動；
- 新增或修改 Fact；
- 接受使用暴力會造成新的 Fact、留下 Evidence，還可能引發因果上的後果；
- 合作解決衝突；
- 嘗試 Merge；
- 開啟用來修正因果的 Branched Timeline；
- 留意自己的心智負荷；
- 設法在 Time Flow 關閉前查清案件。

玩家可以看見：

- 共用的 Main Timeline；
- 目前開啟的 Branched Timeline；
- 其他玩家的 Branched Timeline；
- 已知的 Fact；
- 看得見的衝突；
- 剩餘的資源。

玩家看不見：

- 尚未發現的隱藏 Fact；
- 祕密 Condition；
- 未知的 Evidence；
- 主持人準備的完整因果關聯圖。

## 24. 主要遊戲流程

### 推薦入門劇本

第一次主持或遊玩的話，建議從[玻璃熱協定](./scenarios/glass-fever-protocol-gm-prep.md)開始。這是官方入門劇本，既有簡單的入門遊玩範例，也有完整的遊玩範例，示範主要機制在遊戲中如何運作。

```text
1. 觀察 Evidence 和 Main Timeline。
2. 選定調查目標。
3. 選擇 Time Unit。
4. 花費一顆 Rewind Die，開啟一條 Branched Timeline。
5. 在 Branched Timeline 裡行動。
6. 新增或修改 Fact。
7. 評估局部是否前後一致。
8. 嘗試 Merge。
9. 找出衝突。
10. 透過選擇和百分比行動擲骰解決 Minor Conflict。
11. 採取行動或開啟修正用的 Branched Timeline，解決 Major Conflict。
12. 更新 Main Timeline。
13. 輪到行動的玩家在自己的回合結束時，重新計算心智負荷。
14. 繼續遊戲，直到案件解決或 Rewind Dice 耗盡。
15. 關閉 Time Flow，確定最終的 Main Timeline。
```

## 25. 機制摘要

| 要素 | 功能 |
|---|---|
| Time Unit | Time Flow 內的因果圖上，20 個 Atomic 狀態中的一個 |
| Atomic | 這項規則特性表示 Time Unit 不可分割，也不能從其中某段較短的時間切入 |
| Main Timeline | 大家共用、目前可以觀察到的狀態 |
| 主持人的因果架構 | 案件隱藏的因果關聯圖和 Fact |
| 基本條件 | Fact 成立所需的世界狀態 |
| 相依條件 | 必須有另一項 Fact 才能成立的因果連結 |
| Fact | 在某個狀態下發生的事件或形成的現實 |
| Evidence | Fact 留下、可以觀察到的痕跡 |
| Branched Timeline | 探索另一種可能的狀態 |
| Counter-System | Time Offender 使用的 System，通常另取名稱，與 Investigator 的 System 區別 |
| Time Offender | 主持人操控的敵對非玩家角色，至少有一項目標與玩家相牴觸 |
| Rewind Dice | 用來開啟 Branched Timeline 的能量骰：d4、d6、d8、d10、d12 和 d20 |
| Rewind Percentage | 開啟時的分數，等於 `Rewind Die 點數 / Rewind 距離 x 100` |
| 生命值 | 人體承受傷害的能力，預設為 10 |
| 傷害骰 | 戰鬥中唯一要擲的骰子 |
| Merge | 納入修改後，重新推演因果，直到 Now |
| Major Conflict | 結構上無法相容，必須開啟修正用的 Branched Timeline |
| Minor Conflict | 不同版本之間的局部衝突，透過選擇和百分比行動擲骰解決 |
| 心智負荷 | 精神壓力，會讓嘗試行動時的擲骰結果受到減值，達到 `100` 就會陷入瘋狂 |
| 未 Merged 的 Branched Timeline | 親身經歷過卻未整合的現實，會增加心智負荷 |
| 關閉 | 能量耗盡，原本可以感知的其他可能狀態消失 |
| 結果狀態 | 關閉後唯一可以觀察到的狀態 |
| 未 Merged 的 Branched Timeline | 親身經歷過卻未整合到共用狀態的現實，會增加心智負荷 |
| 關閉 | 能量用盡，原本可以感知的其他可能性消失 |
| 結果狀態 | 關閉後唯一可以觀察到的狀態 |

## 26. 公式

### 心智負荷

```text
角色的心智負荷
= 回合修正值
```

回合修正值：

```text
回合修正值
= 30 x 角色未 Merged 的 Branched Timeline 數量
+ 40 x 角色尚未解決的 Major Conflict 數量
+ 20 x 角色尚未解決的 Minor Conflict 數量
+ 其他仍生效的心智負荷懲罰
```

```text
玩家在自己的回合結束時，心智負荷必須 < 100
心智負荷 >= 100：角色陷入瘋狂
```

### 百分比行動擲骰

```text
最終結果 = 百分位 d10 擲出的原始點數 - 心智負荷
最終結果 >= 門檻：成功
最終結果 < 門檻：失敗
```

百分位 d10 的點數如下：

```text
00 = 0
10 = 10
20 = 20
30 = 30
40 = 40
50 = 50
60 = 60
70 = 70
80 = 80
90 = 90
```

難度門檻（先扣掉心智負荷，再比對擲骰結果）：

| 難度 | 門檻 |
|---|---:|
| 非常容易 | 0 |
| 容易 | 20 |
| 普通 | 50 |
| 困難 | 70 |
| 非常困難 | 90 |
| 不可能 | 100 |

### 解決 Minor Conflict

```text
1. 玩家選擇自己想讓哪個版本成立。
2. 玩家做一次百分比行動擲骰。
3. 成功就採用玩家選的版本。
4. 失敗就採用相反的版本。
```

### 開啟 Branched Timeline

```text
Rewind 距離 = 目標 Time Unit
可以花費任一顆可用的 Rewind Die
Rewind Percentage = (Rewind Die 擲骰結果 / Rewind 距離) x 100
```

```text
Rewind Percentage >= 80：大成功
50 <= Rewind Percentage < 80：部分成功，但有後果
20 < Rewind Percentage < 50：部分失敗
Rewind Percentage <= 20：大失敗
```

部分成功就擲骰查負面後果表。

部分失敗就代表開啟失敗，沒有穩定的 Branched Timeline 開啟。不過，玩家要擲一顆 d10 查部分失敗收穫表。

大失敗就不擲骰決定收穫。

## 27. 簡短範例

Main Timeline 上寫著：

```text
Time Unit 4：實驗室爆炸。
Time Unit 0：Investigator 在 Now 開始執行任務。
```

Evidence 顯示，Alice 在爆炸前就有辦法取得拆彈密碼。

### Alice 的 Branched Timeline

Alice 在 Time Unit 5 開啟一條 Branched Timeline。

她：

1. 打開保險箱；
2. 取出密碼；
3. 拆除炸彈。

她的 Branched Timeline 新增了這項 Fact：

```text
Fact A：炸彈已經拆除。
```

但這麼一來，以下這項核心 Fact 就不可能成立：

```text
主要 Fact：實驗室在 Time Unit 4 爆炸。
```

這項 Major Conflict 使得 Merge 無法完成。

### 修正用的 Branched Timeline

另一名 Investigator 在 Time Unit 6 開啟一條 Branched Timeline。

這名 Investigator：

1. 進入放著保險箱的房間；
2. 把密碼換成假的；
3. 把假文件留在原處。

朝 Now 重新推演因果，結果如下：

1. Alice 取出假密碼；
2. 她沒能拆除炸彈；
3. 爆炸發生；
4. Time Unit 4 的 Fact 又有可能成立了。

這條修正用的 Branched Timeline 解決了 Major Conflict。

## 28. 尚待釐清的設計問題

以下規則還需要測試：

1. 最終結算時，該怎麼衡量有分歧的 Fact 各占多少分量？
2. 有分歧的 Fact 都算同樣的分量嗎？
3. 劇本規則是否可以允許 Investigator 出借或轉讓 Rewind Dice？
4. Branched Timeline 只在開啟時花費一顆 Rewind Die，還是維持下去也要花費能量？
5. 該怎麼限制一條 Branched Timeline 裡的敘事時間？
6. 有幾名角色在同一條 Branched Timeline 裡，該怎麼處理？
7. 玩家可以加入其他玩家的 Branched Timeline 嗎？
8. 如果 Minor Conflict 的影響一路擴散，演變成結構性衝突，會怎麼樣？
9. 已經觀察到的 Evidence 可以從 Main Timeline 上消失嗎？
10. Merge 之後，玩家的記憶會受到什麼影響？
11. 心理分歧的各個等級究竟會帶來哪些後果？
12. 目前設計的 Rewind Dice 各種擲骰結果夠平衡，適合反覆遊玩嗎？
13. 目前設計的戰鬥傷害骰夠平衡，適合反覆遊玩嗎？

## 29. 遊戲宣言

> 時間並不存在。
>
> Now 是過去的因果所產生、可以觀察到的狀態。
>
> 我們無法抵達未來，因為造就未來的原因還不存在。
>
> System 不會回到過去。它會重新推演因果。
>
> Branched Timeline 探索另一條因果鏈，產生另一種可能的狀態。
>
> Merge 會重新推演因果，直到 Now。
>
> 能量耗盡，就再也感知不到疊加狀態。
>
> 最後只剩下一種可以觀察到的結果狀態。
>
> Investigator 必須在 Time Flow 關閉前查明真相。
