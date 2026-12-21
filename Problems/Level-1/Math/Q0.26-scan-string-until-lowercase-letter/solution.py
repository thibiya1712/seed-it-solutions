"""
Problem: Q0.26 - Scan String Until Lowercase Letter
Category: Math
Difficulty: Beginner
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-21
Language: python
"""

s=input()
result=""
for ch in s:
  if ch.islower():
    break
  result+=ch
print(result)
