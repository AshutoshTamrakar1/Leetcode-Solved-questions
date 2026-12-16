# Problem: 950. Reveal Cards In Increasing Order
# Link: https://leetcode.com/problems/reveal-cards-in-increasing-order/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/submissions/detail/1395389642/

class Solution:
    def deckRevealedIncreasing(self, deck: List[int]) -> List[int]:
        deck.sort()
        q = deque(range(len(deck)))
        result = [0] * len(deck)

        for n in deck:
            i = q.popleft()
            result[i] = n

            if q:
                q.append(q.popleft())

        return result
