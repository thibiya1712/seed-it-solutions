"""
Problem: Q0.37 - Leap Year Checker
Category: Math
Difficulty: Beginner
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-21
Language: python
"""

year=int(input())
if year%400==0:
  print("Leap Year")
elif year%100==0:
  print("Not a Leap Year")
elif year%4==0:
  print("Leap Year")
else:
  print("Not a Leap Year")
