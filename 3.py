def getMaxProfit(pnl, k):
    n = len(pnl)
    maxProfit = float('-inf')

    for i in range(n):
        currentSum = 0
        for j in range(i, min(i + k, n)):
            currentSum += pnl[j]
            if currentSum > maxProfit:
                maxProfit = currentSum

    return maxProfit


# Input
n = int(input())

pnl = []
for _ in range(n):
    pnl.append(int(input()))

k = int(input())

# Output
print(getMaxProfit(pnl, k))