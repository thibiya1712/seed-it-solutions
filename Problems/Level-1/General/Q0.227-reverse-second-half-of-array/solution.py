"""
Problem: Q0.227 - Reverse Second Half of Array
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-31
Language: python
"""

n=int(input())
a=list(map(int,input().split()))
a[n//2:]=a[n//2:][::-1]
print(*a)
