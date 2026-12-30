# 遊戲流程模擬

這份檔案是遊戲流程模擬的索引。

官方提供的流程示範可以直接照著玩。這些示範必須嚴格遵循《**Causality**》的現行規則，因此都收錄在各劇本中，隨劇本一併更新：

- [玻璃熱協定](./scenarios/glass-fever-protocol-gm-prep.md)：推薦的入門劇本，包含入門模式和完整模式。
- [灰燼營](./scenarios/ashfall-battalion-gm-prep.md)
- [鐘錶匠的孩子](./scenarios/clockmakers-child-gm-prep.md)
- [鐵證人](./scenarios/iron-witness-gm-prep.md)
- [公開紀錄陷阱](./scenarios/public-record-trap-gm-prep.md)

各劇本的流程示範都使用 `scripts/simulate_dice_rolls.py`，套用現行的 **Rewind Dice** 公式，並在劇本結束時重新計算遊戲統計數據。
