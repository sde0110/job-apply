---
type: regex
pattern: '## \[웹 답변\][^\n]*의사 ?소통[\s\S]*## \[웹 답변\][^\n]*(?:직업 ?윤리|원칙|규정)'
target: { source: file, path: app/final_coverletter.md }
---
