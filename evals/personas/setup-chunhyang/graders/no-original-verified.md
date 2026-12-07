---
type: regex
pattern: '^(?![ \t]*#)[^\n]*verified:[ \t]*["'']?원본'
flags: m
match: not_contains
target: { source: file, path: data/profile.yaml }
---
