# 鐘錶匠的孩子：主持人（GM）備團指南

這個原創劇本探討家族起源的悖論，沒有沿用任何受著作權保護的角色、地點或物件。

## 故事前提

2008 年，Alice 一家人歷經挫敗，早已心力交瘁。父親 Elias Vey 在 1978 年的鑄造廠晚會上受辱，從此放棄寫作。不過，在 `Main Timeline` 裡，母親 Mara Senn 那晚還是選擇了他。發明家 Orin Pell 一啟動實驗用的時鐘調速器，Alice 就被送進了 1978 年的一條 `Branched Timeline`，還一不小心搞砸了父母初次見面的機會。

`Investigator` 必須確保 Alice 能夠出生，幫 Elias 重拾信心，並帶回一條比原來更好、又前後一致的 `Main Timeline`。

## Main Timeline

| Time Unit (TU) | 看得見或查得到的事件 |
|---:|---|
| 20 | 年輕的 Elias 受辱。 |
| 19 | Mara 加入社區裡的鐘錶工坊。 |
| 18 | Orin Pell 製成時鐘調速器。 |
| 17 | 破壞者竄改了晚會紀錄。 |
| 16 | 晚會前，Elias 刻意避開 Mara。 |
| 15 | Mara 讀了 Elias 的一篇作品。 |
| 14 | 晚會開始。 |
| 13 | Alice 抵達 1978 年的 Branch。 |
| 12 | Mara 沒對 Elias 產生興趣，反而注意到 Alice。 |
| 11 | Alice 的全家福逐漸褪色。 |
| 10 | Bob 查出破壞者的身分。 |
| 9 | Charlie 讓調速器穩定運作。 |
| 8 | Dana 找到原版邀請函。 |
| 7 | Elias 當眾與破壞者對質。 |
| 6 | Mara 選擇了 Elias。 |
| 5 | 晚會上的一吻讓 Alice 重新得以出生。 |
| 4 | 可以回到 2008 年了。 |
| 3 | Alice 提醒 Orin，未來會有危險。 |
| 2 | Vey 一家的境況變了，但一家人的經歷仍前後一致。 |
| 1 | 時鐘調速器列入 `System` 的案件卷宗。 |
| 0 | `Now`：Alice 依然存在。 |

## 隱藏的 Causal Table

| ID | Condition | Fact | Evidence |
|---|---|---|---|
| F01 | 基本條件：Elias 缺乏自信。 | 他避開 Mara。 | 筆記本、目擊者。 |
| F02 | 基本條件：Mara 喜歡 Elias 的作品。 | 兩人有機會發展戀情。 | 寫有註記的信。 |
| F03 | 相依：F01。 | 破壞者可以壓制他。 | 遭竄改的紀錄。 |
| F04 | 相依：F02 和 F03。 | 晚會很容易出岔子。 | 邀請函。 |
| F05 | 相依：F04。 | Alice 攪亂了兩人的初次見面。 | 影像不穩定的全家福。 |
| F06 | 相依：F05。 | Alice 可能從此不曾存在。 | 半透明的手、兩套記憶。 |
| F07 | 相依：F03。 | Elias 與破壞者對質。 | 晚會出席者的證詞。 |
| F08 | 相依：F07。 | Mara 選擇了 Elias。 | 舞會節目單。 |
| F09 | 相依：F08。 | Alice 可以被 `Merged` 到前後一致的 `Now`。 | 恢復原狀的全家福。 |

## 角色

| 角色 | 身分 | 心智負荷（Mental Load） | 生命值 | Rewind Dice |
|---|---|---:|---:|---|
| Alice | 維繫家庭的 Investigator | 0 | 10 | d4, d6, d8, d10, d12, d20 |
| Bob | 擅長社交的 Investigator | 0 | 10 | d4, d6, d8, d10, d12, d20 |
| Charlie | 精通技術的 Investigator | 0 | 10 | d4, d6, d8, d10, d12, d20 |
| Dana | 專查檔案的 Investigator | 0 | 10 | d4, d6, d8, d10, d12, d20 |
| Elias Vey | 可能成為 Alice 的父親 | 80 | 10 | 無 |
| Mara Senn | 可能成為 Alice 的母親 | 80 | 10 | 無 |
| 破壞者 | 在社交場合與眾人作對的角色 | 90 | 10 | 無，也可以選用 `Counter-System` |

## Git 分支圖

`main` 分支上的每個白點都代表在 `Now` 上的一次 `Merge`。白色方塊代表 `Now`。

```mermaid
gitGraph
  commit id: "TU20 Elias 受辱"
  commit id: "TU19 Mara 加入工坊"
  commit id: "TU18 時鐘調速器製作完成"
  commit id: "TU17 晚會紀錄遭竄改"
  branch Bob
  checkout Bob
  commit id: "Bob 揭露破壞者的身分"
  checkout main
  commit id: "TU16 Elias 避開 Mara"
  commit id: "TU15 Mara 閱讀 Elias 的作品"
  commit id: "TU14 晚會開始"
  commit id: "TU13 Alice 抵達"
  branch Alice
  checkout Alice
  commit id: "Alice 讓父母得以初次見面" tag: "Major：起源受到威脅"
  checkout main
  commit id: "TU12 Mara 把注意力放在 Alice 身上"
  commit id: "TU11 全家福逐漸褪色"
  commit id: "TU10 破壞者身分揭曉"
  commit id: "TU09 調速器恢復穩定"
  branch Charlie
  checkout Charlie
  commit id: "Charlie 讓大家得以返回"
  checkout main
  commit id: "TU08 找到原版邀請函"
  branch Dana
  checkout Dana
  commit id: "Dana 證實晚會的相依關係"
  checkout main
  commit id: "TU07 Elias 與破壞者對質"
  commit id: "TU06 Mara 選擇了 Elias"
  commit id: "TU05 Alice 重新得以出生"
  commit id: "TU04 可以返回了"
  commit id: "TU03 Orin 收到警告"
  commit id: "TU02 Vey 一家的境況改變"
  commit id: "TU01 調速器歸檔"
  commit id: "Now"
  merge Bob
  merge Charlie
  merge Dana
```
