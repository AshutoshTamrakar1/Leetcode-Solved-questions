# Problem: 804. Unique Morse Code Words
# Link: https://leetcode.com/problems/unique-morse-code-words/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/problems/unique-morse-code-words/submissions/865382082/

class Solution:
    def uniqueMorseRepresentations(self, words: List[str]) -> int:
        morse = [".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]
        eng = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
        m_edict = dict(zip(eng, morse))
        ans = set()
        for word in words:
            decode = ""
            for i in word:
                decode = decode + m_edict[i]
            ans.add(decode)
        return len(ans)
