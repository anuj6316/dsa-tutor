## 2024-05-23 - [SFTTrainer Packing Optimization]
**Learning:** `trl`'s `SFTTrainer` has a `packing` argument that, when set to `True`, packs multiple short sequences into the same input sequence up to `max_seq_length`. This can significantly speed up training (up to 5x) by reducing the number of padding tokens processed.
**Action:** Always check `packing=True` for SFT tasks with short sequences to maximize training throughput.
