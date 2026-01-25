## 2026-01-25 - [Training] Disabled Packing Optimization
**Learning:** Found `packing = False` in `SFTTrainer` config despite a comment explicitly stating it could speed up training by 5x. This indicates a potential "safe default" that was left unoptimized.
**Action:** Always check configuration booleans against their accompanying comments for missed optimization opportunities.
