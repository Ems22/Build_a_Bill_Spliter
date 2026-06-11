running_total = 0

num_of_friends = 4

appetizers = 37.89
main_courses = 57.34
desserts = 39.39
drinks = 64.21

running_total += appetizers + main_courses + desserts + drinks
running_total = round(running_total, 2) # Not part of origional code 
print('Total bill so far:', running_total)

tip = running_total * 0.25
tip = round(tip, 2) # Not part of origional code
print('Tip amount:', tip)

running_total += tip
running_total = round(running_total, 2)
print('Total with tip:', running_total)

final_bill = running_total / num_of_friends
final_bill = round(final_bill, 2) # Not part of origional code
print('Bill per person:', final_bill)

each_pays = round(final_bill, 2)
print('Each person pays:', each_pays)
