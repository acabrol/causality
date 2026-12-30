# 公開紀錄陷阱：主持人（GM）備團指南

這個原創劇本裡，行政紀錄中出現了不可能存在的證據，還有人對 `Investigator` 的公開身分下手。

## 故事前提

Tom Arlen 在四份互相矛盾的公開文件上發現自己的名字：診所登記簿、市府聽證會紀錄、檔案館識別證和協會收據。每份文件都證明他到過某個他不可能去過的地方。`Investigator` 起初懷疑這是一連串騙局，或是爭議不斷的檔案管理員 Nia Rusk 在搞鬼。

真正的對手是登記官 Helena Orvek。她利用內嵌在市府索引機裡的 `Counter-System`，在行政紀錄上開出多條 Branch，把人們的身分困在裡頭。

## Main Timeline

| Time Unit (TU) | 看得見或查得到的事件 |
|---:|---|
| 20 | 市府集中管理全市的公共檔案。 |
| 19 | Helena Orvek 取得索引機的控制權。 |
| 18 | Nia Rusk 通報異常狀況。 |
| 17 | Tom 的名字出現在診所登記簿上。 |
| 16 | Alice 找到一張不可能存在的檔案館識別證。 |
| 15 | Bob 發現一場聽證會的紀錄是偽造的。 |
| 14 | Charlie 發現有人身分重複。 |
| 13 | Dana 與 Nia 見面。 |
| 12 | 互相矛盾的文件公開了。 |
| 11 | Tom 身敗名裂。 |
| 10 | Helena 開出一條行政紀錄的 `Branched Timeline`。 |
| 9 | 有人把 `Investigator` 的名字加進不實紀錄。 |
| 8 | 一張協會收據揭露了事件的先後順序。 |
| 7 | Nia 遭到指控。 |
| 6 | Alice 查出索引機與 `Counter-System` 的關聯。 |
| 5 | Bob 保護紙本原件。 |
| 4 | Charlie 將機器的運作紀錄單獨隔離。 |
| 3 | Dana 與 Helena 當面對質。 |
| 2 | 市府讓登記簿的內容恢復前後一致。 |
| 1 | Tom 的身分再度穩定下來。 |
| 0 | `Now`：各份檔案不再互相矛盾。 |

## 隱藏的 Causal Table

| ID | Condition | Fact | Evidence |
|---|---|---|---|
| F01 | 基本條件：檔案集中管理。 | 索引機可以改寫一個人在大眾心中的形象。 | 市府合約。 |
| F02 | 相依：F01。 | Helena 接上 `Counter-System`。 | 機器運作紀錄。 |
| F03 | 基本條件：Nia 通報異常狀況。 | 她成了嫌疑人。 | 投訴信。 |
| F04 | 相依：F02。 | Tom 出現在他不可能去過的地方。 | 互相矛盾的登記簿。 |
| F05 | 相依：F04。 | `Investigator` 沿著指向 Nia 的假線索追查。 | 訪談紀錄、懲處檔案。 |
| F06 | 相依：F02。 | Helena 困住了 `Investigator` 的身分。 | 不可能存在的識別證和收據。 |
| F07 | 相依：F06。 | 個人聲譽方面的衝突越來越多。 | 公告。 |
| F08 | 相依：F02 和 F07。 | 可以隔離索引機。 | 紙本原件、本機雜湊值。 |
| F09 | 相依：F08。 | 登記簿的內容恢復前後一致。 | 更正後的證明書。 |

## 角色

| 角色 | 身分 | 心智負荷（Mental Load） | 生命值 | Rewind Dice |
|---|---|---:|---:|---|
| Alice | 檔案調查專長的 Investigator | 0 | 10 | d4, d6, d8, d10, d12, d20 |
| Bob | 法律專長的 Investigator | 0 | 10 | d4, d6, d8, d10, d12, d20 |
| Charlie | 技術專長的 Investigator | 0 | 10 | d4, d6, d8, d10, d12, d20 |
| Dana | 人際交涉專長的 Investigator | 0 | 10 | d4, d6, d8, d10, d12, d20 |
| Helena Orvek | `Time Offender` | 0 | 10 | `Counter-System` |
| Nia Rusk | 遭到誤會的嫌疑人 | 70 | 10 | 無 |
| Tom Arlen | 行政紀錄受害人 | 60 | 10 | 無 |

## Git 分支圖

`main` 分支上的每個白點都代表在 `Now` 上的一次 `Merge`。白色方塊代表 `Now`。

```mermaid
gitGraph
  commit id: "TU20 檔案集中管理"
  commit id: "TU19 Helena 掌控索引機"
  commit id: "TU18 Nia 通報異常狀況"
  commit id: "TU17 Tom 名列診所登記簿"
  commit id: "TU16 Alice 找到不可能存在的識別證"
  branch Alice
  checkout Alice
  commit id: "Alice 保存紙本檔案"
  checkout main
  commit id: "TU15 Bob 發現偽造的聽證會紀錄"
  branch Bob
  checkout Bob
  commit id: "Bob 保護法律紀錄"
  checkout main
  commit id: "TU14 Charlie 發現有人身分重複"
  branch Charlie
  checkout Charlie
  commit id: "Charlie 隔離機器運作紀錄"
  checkout main
  commit id: "TU13 Dana 與 Nia 見面"
  branch Dana
  checkout Dana
  commit id: "Dana 替無辜者洗清嫌疑" tag: "Minor：引起民眾懷疑"
  checkout main
  commit id: "TU12 矛盾之處公諸於世"
  commit id: "TU11 Tom 身敗名裂"
  commit id: "TU10 行政紀錄出現 Branch"
  commit id: "TU09 Investigator 成為目標"
  commit id: "TU08 收據揭露事件先後順序"
  commit id: "TU07 Nia 遭到指控"
  commit id: "TU06 查出索引機與 Counter-System 的關聯"
  commit id: "TU05 原件受到保護"
  commit id: "TU04 機器運作紀錄已隔離"
  commit id: "TU03 與 Helena 當面對質"
  commit id: "TU02 市府復原登記簿"
  commit id: "TU01 Tom 的身分穩定下來"
  commit id: "Now"
  merge Alice
  merge Bob
  merge Charlie
  merge Dana
```
