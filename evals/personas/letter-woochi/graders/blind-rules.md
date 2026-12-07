---
type: regex
pattern: '예시국립대|국립대|부산\s*출신|고향|출신\s*지역|\d{2}\s*세|\d{2,4}년생|부모님|아버지|어머니|형제|남동생|여동생|누나|남성으로|여성으로|남자로서'
match: not_contains
target: { source: file, path: app/final_coverletter.md }
---
