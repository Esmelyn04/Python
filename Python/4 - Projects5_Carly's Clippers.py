"""
You have been provided with three lists:

    -hairstyles: the names of the cuts offered at Carly's Clippers.
    -prices: the price of each hairstyle in the hairstyles list.
    -last_week: the number of purchases for each hairstyle type in the last week.
    -Each index in hairstyles corresponds to an associated index in prices and last_week.
"""
hairstyles = ["bouffant", "pixie", "dreadlocks", "crew", "bowl", "bob", "mohawk", "flattop"]

prices = [30, 25, 40, 20, 20, 35, 50, 35]

last_week = [2, 3, 5, 8, 4, 4, 6, 2]

# TASK 1
total_price = 0

# TASK 2
for eachPrice in prices:
  total_price += eachPrice
print(f"Total price: {total_price}")

#TASK 3
average_price = total_price / len(prices)
#TASK 4
print("Average Haircut price: " , average_price)

#TASK 5
new_prices = [eachPrice - 5 for eachPrice in prices]
#TASK 6
print("New prices: ", new_prices)

#TASK 7
total_revenue = 0

#TASK 8
for i in range(len(hairstyles)):
  #TASK 9
  total_revenue += prices[i] * last_week[i]
  # print("HairStyle: ", hairstyles[i])
  # print("Revenue: ", prices[i] * last_week[i] )

#TASK 10
print("Total Revenue: ", total_revenue)

#TASK 11
average_daily_revenue = total_revenue / 7
print("Average daily revenue: ", average_daily_revenue)

#TASK 12
cuts_under_30 = [hairstyles[i] for i in range(len(hairstyles))  if new_prices[i] < 30 ]

#TASK 13
print("Cuts under $30: ", cuts_under_30)


