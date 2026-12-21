"""
Problem: Q0.24 - Maximum of Two Numbers using Ternary
Category: Math
Difficulty: Beginner
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-21
Language: python
"""

a,b=map(int,input().split())
maxi=(a if a>b else b)
print(maxi)
