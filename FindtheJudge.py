# For the judge:
# - In-degree = n - 1
# - Out-degree = 0
# We can simplify both conditions using one array called trust_score.

class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        trust_score = [0] * (n + 1)

        for a, b in trust:
            # Person a trusts someone, so decrease their score
            trust_score[a] -= 1

            # Person b is trusted by someone, so increase their score
            trust_score[b] += 1

        # The judge must have a score of exactly n - 1
        for person in range(1, n + 1):
            if trust_score[person] == n - 1:
                return person

        return -1

# Time Complexity: O(n + t) - We process all trust pairs and check all people.
# Space Complexity: O(n) - The score array stores one value per person.
# t = number of trust relationships.