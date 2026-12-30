"""
Problem: Q0.323 - Top K Frequent Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-30
Language: python
"""

from collections import Counter
n=int(input())
nums=list(map(int,input().split()))
k=int(input())
count=Counter(nums)
result =count.most_common(k)
for i,j in result:
  print(i,end=" ")
