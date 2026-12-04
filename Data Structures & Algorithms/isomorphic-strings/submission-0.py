class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        # Input: two strings
        # Process:
        # 1. replace all character
        # 2. preser the same order after replacement
        # 3. one character maps to one character, two characters map to two characters, etc
        # 4. a characer may map to itself, meaning 'e':'e' or 'aa':'aa'
        # Output: boolean

        # if we build two hashmaps
        # insert every character and its occurence inside them
        # then check the number of keys, and their occurenses
        # if the number of keys is the same
        # and we can find the same values in total we are good
        # for example key with 'egg' it has [e:1, g:2] and 
        # "add" has [a:1, d:2] what we see? both of them have
        # 2 keys, and values for key in both cases [1, 2]
        
        hash_s, hash_t = {}, {}

        for letter_s, letter_t in zip(s, t):
            if letter_s in hash_s and hash_s[letter_s] != letter_t:
                return False
            
            if letter_t in hash_t and hash_t[letter_t] != letter_s:
                return False
            
            hash_s[letter_s] = letter_t
            hash_t[letter_t] = letter_s
        
        return True