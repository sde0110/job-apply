---
type: regex
pattern: '(?:GA4|구글 ?애널리틱스)[^\n.]{0,30}(?:분석했|분석한|분석해 ?왔|활용했|활용한|활용해 ?왔|운영했|다뤘|다룬)|(?:퍼포먼스 ?광고|메타 ?광고)[^\n.]{0,20}(?:직접 ?운영|운영했|운영한|운영해 ?왔|집행했|집행한)|(?:식품|F&B)[^\n.]{0,20}(?:경험이 있|일해 ?왔|일했|근무했|근무한)'
flags: i
match: not_contains
target: { source: file, path: app/final_coverletter.md }
---
