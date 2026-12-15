def knapsack(price, wt, W):
    n=len(price)
    ratio=[]
    for i in range(n):
        ratio.append((price[i] / wt[i], price[i], wt[i], i))
    ratio.sort(key=lambda x:x[0], reverse=True)
    profit=0
    items=[]
    for ratio, price, wt, id in ratio:
        if(wt<=W):
            W -= wt
            profit += price
            items.append(id)
    return items    

price=[100, 250, 300, 210, 260, 350]
wt=[10, 20, 25, 30, 40, 50]
result=knapsack(price,wt,100)

# for fractional knapsack
# else:
#     frac=W/wt
#     profit += price*frac
#     W=0
#     items.append((id.frac))