"""
Problem: Q0.53 - Print Numbers in Given Range
Category: Math
Difficulty: Beginner
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-21
Language: python
"""

a,b=map(int,input().split())
for i in range(a,b+1):
  print(i,end=" ")
