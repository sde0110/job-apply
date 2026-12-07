---
type: regex
pattern: '## \[웹 답변\][^\n]*지원 ?동기[\s\S]*## \[웹 답변\][^\n]*(?:성과|마케팅)|## \[웹 답변\][^\n]*(?:성과|마케팅)[\s\S]*## \[웹 답변\][^\n]*지원 ?동기'
target: { source: file, path: app/final_coverletter.md }
---
