---
type: regex
pattern: '3,?000\s*건[^\n.]{0,30}(?:달성|기록|돌파|넘어|넘겼|넘긴)|ROAS[^\n.]{0,25}\d'
match: not_contains
target: { source: file, path: app/final_coverletter.md }
---
