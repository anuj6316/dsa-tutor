## 2024-05-22 - Package Lock Conflict
**Learning:** React + Vite projects initialized via templates might include 'package-lock.json' by default. When using 'pnpm', this file causes conflicts and should be removed immediately to prevent mixed lockfile issues.
**Action:** Always check for and delete 'package-lock.json' in 'pnpm' managed projects.
