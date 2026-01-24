# BOLT'S JOURNAL - CRITICAL LEARNINGS ONLY

## 2024-05-23 - [SFTTrainer Packing Optimization]
**Learning:** `SFTTrainer` in `trl` supports `packing=True` which can speed up training by 5x for short sequences, but it was disabled in the notebook despite comments suggesting otherwise.
**Action:** Always check `SFTTrainer` configuration for `packing` parameter when optimizing LLM fine-tuning scripts.
