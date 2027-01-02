class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        if amount < 1:
            return 0

        minDP = [float('inf')] *(amount+1)
        minDP[0] = 0

        for i in range(1,amount+1):
            for coin in coins:
                if coin <=i and minDP[i-coin] != float('inf'):
                    minDP[i] = min(minDP[i], 1+minDP[i-coin])
        if minDP[amount] == float('inf'):
            return -1

        return minDP[amount]