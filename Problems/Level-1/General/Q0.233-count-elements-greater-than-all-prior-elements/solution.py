"""
Problem: Q0.233 - Count Elements Greater Than All Prior Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-29
Language: python
"""

n=int(input())
a=list(map(int,input().split()))
count=1
m=a[0]
for i in range(1,n):
  if a[i]>m:
    count+=1
    m=a[i]
print(count)
