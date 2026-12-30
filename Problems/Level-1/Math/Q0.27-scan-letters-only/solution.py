"""
Problem: Q0.27 - Scan Letters Only
Category: Math
Difficulty: Beginner
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-30
Language: python
"""

s=input()
ans=""
for i in s:
  if i.isalpha():
    ans+=i
  else:
    break
print(ans)
