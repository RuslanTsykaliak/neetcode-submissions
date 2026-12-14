class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # here we are given a list of words, and we need to return array or array of words grouped as anagrams, meaning the same words based on letter/character in them, [cat, act]...
        # What build in functions can we use? defaultdict(list), hashmap [0] * 26 for characters
        # append(), list, .values(), [tuple()]

        anagrams = defaultdict(list)


        for word in strs:
            count_characters = [0] * 26
            for character in word:
                count_characters[ord(character) - ord('a')] += 1
            anagrams[tuple(count_characters)].append(word)
        return list(anagrams.values())