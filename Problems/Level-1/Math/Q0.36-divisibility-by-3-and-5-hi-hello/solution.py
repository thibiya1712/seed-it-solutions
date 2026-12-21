"""
Problem: Q0.36 - Divisibility by 3 and 5 (Hi-Hello)
Category: Math
Difficulty: Beginner
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-21
Language: python
"""

a=int(input())
if(a%3==0 and a%5==0):
  print("HiHello")
elif(a%3==0):
  print("Hi")
elif(a%5==0):
  print("Hello")
