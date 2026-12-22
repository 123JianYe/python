# exercise01
# 根据月日，计算是这一年的第几天
year = int(input("请输入年份："))
month = int(input("请输入月份："))
day = int(input("请输入日期："))

# 平年每月天数，元组
month_days = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
count = 0
# 累加前面月份天数
for i in range(month - 1):
    count += month_days[i]
count += day

# 判断闰年，2月之后多+1天
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    if month > 2:
        count += 1

print(f"该日期是这一年的第 {count} 天")