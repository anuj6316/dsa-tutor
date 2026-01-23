# Bolt's Journal

## 2024-12-07 - Enable Packing for SFTTrainer
**Learning:** `SFTTrainer` from `trl` supports `packing=True` which can significantly speed up training (up to 5x) for short sequences by packing multiple examples into a single sequence of `max_seq_length`. This was disabled in the notebook but is a valuable optimization.
**Action:** Always check `SFTTrainer` configuration for `packing` when dealing with short text examples.
