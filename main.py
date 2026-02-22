import numpy as np


tempeartures = np.random.randint(low = -10, high=100, size = (30,12))

rows,columns = tempeartures.shape
total_temperatures = rows * columns

highest_temp = np.max(tempeartures)
lowest_temp = np.min(tempeartures)
yearly_average = np.mean(tempeartures)
temp_sd = np.std(tempeartures)

avg_monthly_temp = np.mean(tempeartures,axis=0)
avg_daily_temp = np.mean(tempeartures, axis=1)
coldest_month_temp = np.min(avg_monthly_temp)
hotest_month_temp = np.max(avg_monthly_temp)
coldest_day_temp = np.min(avg_daily_temp)
hotest_day_temp = np.max(avg_daily_temp)

months = [
    "January","February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]



loc_coldest_month = np.argmin(avg_monthly_temp)
coldest_month = months[loc_coldest_month]

loc_hotest_month = np.argmax(avg_monthly_temp)
hotest_month = months[loc_hotest_month]


loc_coldest_day = np.argmin(avg_daily_temp) + 1
loc_hotest_day = np.argmax(avg_daily_temp) + 1


print(tempeartures)
print(f"Hotest Day: {highest_temp}")
print(f"Coldest Day: {lowest_temp}")
print(f"Yearly Average: {yearly_average}")
print(f"Total Temperature: {total_temperatures}")
print(f"Standard Deviation: {temp_sd}")
print(f"Coldest Month: {coldest_month}: {coldest_month_temp}")
print(f"Hotest Month: {hotest_month}: {hotest_month_temp}")
print(f"Coldest Day: Day {loc_coldest_day}: {coldest_day_temp}")
print(f"Hotest Day: Day {loc_hotest_day} : {hotest_day_temp}")

