import numpy as np

# A
class1 = np.array([28, 98, 88, 75, 48, 67, 91, 100])
class2 = np.array([89, 100, 24, 47, 89, 21, 95, 90])

# B
class1_max = np.max(class1)
class2_max = np.max(class2)
print(f"Class 1 max: {class1_max}")
print(f"Class 2 max: {class2_max}")

class1_min = np.min(class1)
class2_min = np.min(class2)
print(f"Class 1 min: {class1_min}")
print(f"Class 2 min: {class2_min}")

# C
class1_new = (-class1).argsort()
class2_new = (-class2).argsort()
print(f"Class 1 new: {class1_new}")
print(f"Class 2 new: {class2_new}")

# D 
class1_length = class1.size
class2_length = class2.size
print(f"Class 1 length: {class1_length}")
print(f"Class 2 length: {class2_length}")

class1_top_scores = class1[class1_length - 3: class1_length]
class2_top_scores = class2[class2_length - 3: class2_length]
print(f"Class 1 Top Scores: {class1_top_scores}")
print(f"Class 2 Top Scores: {class2_top_scores}")

# E
class1_new[7] = 10
print(f"Updated class 1 with new score: {class1_new}")

# F (adding extra credit)
class2_new[3] = class2_new[3] + 5
print(f"Updated with extra credit for class 2: {class2_new}")

# G How many students in each class scored over an 80?
class1_over_80 = 0
class2_over_80 = 0

for score in class1:
  if score > 80:
    class1_over_80 += 1

for score in class2:
  if score > 80:
    class2_over_80 += 1
      
print(f"Scores over 80 in class 1: {class1_over_80}")
print(f"Scores of 80 in class 2: {class2_over_80}")

# H Failing students
class1_passing_scores = np.array([])
class2_passing_scores = np.array([])

for score in class1:
  if score > 50:
    np.append(class1_passing_scores, score)

for score in class2:
  if score > 50:
    np.append(class2_passing_scores, score)

print(f"Class 1 passing scores: {class1_passing_scores}")
print(f"Class 2 passing scores: {class2_passing_scores}")

# EXERCISE 1
commute_times = np.array([17, 16, 20, 24, 22, 15, 21, 15, 17, 22])
max = np.max(commute_times)
min = np.min(commute_times)
mean = np.mean(commute_times)
median = np.median(commute_times)

print(f"Max: {max}")
print(f"Min: {min}")
print(f"Mean: {mean}")
print(f"Median: {median}")

commute_times[3] = 18
mean = np.mean(commute_times)
print(f"New mean: {mean}")

sum = np.sum(commute_times > 20)
print(f"Total commutes over 20 minutes: {sum}")

# EXERCISE 2
tesla_stock = np.array([[1/2, 1/3, 1/4, 1/5, 1/8, 1/9, 1/10, 1/11, 1/12], 
 [200, 201, 202, 203, 204, 205, 206, 207, 208]])

# A: Mean closing price 
mean_closing_price = np.mean(tesla_stock[1])
print(f"Mean closing price: {mean_closing_price}")

median_closing_price = np.median(tesla_stock[1])
print(f"Median closing price: {median_closing_price}")

max_closing_price = np.max(tesla_stock[1])
print(f"Max closing price: {max_closing_price}")

min_closing_price = np.min(tesla_stock[1])
print(f"Min closing price: {min_closing_price}")

# B: How many days did the closing price exceed $250?

high_closing_price = np.sum(tesla_stock > 250)
print(f"Days with closing price over $250: {high_closing_price}")






