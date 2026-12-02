'''
Problem: Valid Anagram
Platform: LeetCode
Problem NO: 242
Description: Given two strings s and t, return true if t is an anagram of s, and false otherwise.
Pattern: Character Frequency
Approach: 2 Approaches
1. Sort both strings and compare them.
2. Count the frequency of each character in both strings and compare the counts.
Time Complexity: O(nlogn) for sorting approach, O(n) for counting approach
space Complexity: O(1) for sorting approach, O(n) for counting approach
'''

#Approach 1: Sorting
def isAnagram(s,t):
    if sorted(s)==sorted(t):
        return True
    else:
        return False

#Approach 2: Counting
def isAnagram(s,t):
    if len(s)!=len(t):
        return False
    freq = {}
    for ch in s:
        if ch in freq:
            freq[ch]+=1
        else:
            freq[ch]=1
    for ch in t:
        if ch not in freq:
            return False
        freq[ch]-=1

        if freq[ch]<0:
            return False
    return True