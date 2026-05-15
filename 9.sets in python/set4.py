days = {'mon','tue','wed','thu','fri','sat','sun'}
day_1 = {'sat','sun','tue'}
day_2 = {'mon','wed','fri'}
months = {'jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec'}
month_1 = {'jan','mar','may','jul','sep','nov'}
month_2 = {'feb','apr','jun','aug','oct','dec'}
print(day_1.issubset(days))
print(day_2.issubset(days))
print(day_1.issubset(day_2))
print(month_1.issubset(months))
print(month_1.issubset(month_2))
print(month_2.issubset(months))
print(month_2.isdisjoint(months))
print(month_2.isdisjoint(month_1))
print(month_1.isdisjoint(months))
print(days.issuperset(day_1))
print(day_1.issuperset(day_2))
print(days.issuperset(day_2))
print(days.isdisjoint(day_2))
print(day_1.isdisjoint(day_2))