---
type: regex
pattern: '## \[웹 답변\][^\n]*성장[\s\S]*## \[웹 답변\][^\n]*(?:지원 ?동기|포부)[\s\S]*## \[웹 답변\][^\n]*(?:함께|협업|목표)'
target: { source: file, path: app/final_coverletter.md }
---
