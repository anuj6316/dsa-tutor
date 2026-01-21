## 2024-05-23 - [Discrepancy in Training Configuration]
**Learning:** Found a discrepancy between provided context (which stated `packing = True`) and actual code (`packing = False`) in `nb/Llama3.1_(8B)-Alpaca.ipynb`. `packing = True` allows for significantly faster training (up to 5x) by packing short sequences.
**Action:** Always verify configuration parameters in code even when documentation or memory asserts a specific state. Enabling `packing` in `SFTTrainer` is a high-impact optimization for this project's fine-tuning tasks.
