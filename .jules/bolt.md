## 2024-05-15 - Removed lodash to reduce bundle size
**Learning:** `lodash` was only being used for a single `difference` operation on a very small array (`parts` and `audioParts`). The lodash dependency was adding roughly 24KB to the gzipped JS bundle size.
**Action:** Replaced `difference(parts, audioParts)` with `parts.filter(p => !audioParts.includes(p))`. It's better to use native array methods instead of a large library like `lodash` for simple operations. Removed `lodash` and `@types/lodash` dependencies from `package.json`.
