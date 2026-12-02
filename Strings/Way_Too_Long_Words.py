'''
Problem: way too long words
Platform: Codeforces
Problem NO: 71A 
Description: Sometimes some words like "localization" or "internationalization" are so long that writing them many times in one text is quite tiresome.
Let's consider a word too long, if its length is strictly more than 10 characters. All too long words should be replaced with a special abbreviation. This abbreviation is made like this: we write down the first and the last letter of a word and between them we write the number of letters between them. That number is in decimal system and doesn't contain any leading zeroes.
For example, "localization" will be replaced by "l10n", and "internationalization" will be replaced by "i18n".
You are suggested to use this method of abbreviation for all too long words
Approach: Using string slicing and length checking, we can abbreviate words longer than 10 characters.
Time Complexity: O(n) where n is the number of words in the input, since we need to check each word's length and potentially create a new string for it.
space Complexity: O(n) for storing the output list of words, where n is the number of words in the input.
'''

n = int(input())    

for _ in range(n):
    s = input()
    if len(s) > 10:
        print(s[0]+str(len(s[1:-1]))+s[-1])
    else:
        print(s)