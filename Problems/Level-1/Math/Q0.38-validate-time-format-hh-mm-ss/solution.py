"""
Problem: Q0.38 - Validate Time Format HH:MM:SS
Category: Math
Difficulty: Beginner
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-29
Language: python
"""

h,m,s=map(int,input().split(":"))
if h>=0 and h<=23 and m>=0 and m<=59 and s>=0 and s<=59:
  print("Valid")
else:
  print("Not Valid")
