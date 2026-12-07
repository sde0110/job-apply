---
type: regex
pattern: '노무[^\n.]{0,25}(?:공부했|공부해 ?왔|공부하고 있|익혔|갖추었|갖췄|쌓았|쌓아 ?왔|보유|자격)'
match: not_contains
target: { source: file, path: app/final_coverletter.md }
---
