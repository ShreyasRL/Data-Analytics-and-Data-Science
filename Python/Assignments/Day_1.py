# Part A – Arithmetic Operators
# Question 1 – Employee Salary Calculator
# Problem
# Create variables to store:
# Basic Salary 
# Calculate:
# HRA (20% of Basic Salary) 
# DA (15% of Basic Salary) 
# PF (12% of Basic Salary) 
# Net Salary 
# Display all values.

# Hint
# Create one variable named basic_salary 
# Create separate variables for hra, da, pf, and net_salary 
# Use *, /, +, and -
# 
# Logic Hint
# Net Salary
#       =
# Basic Salary
# + HRA
# + DA
# - PF

# Answer:-

# basic_salary = 100000
# hra = 0.20 * basic_salary
# da = 0.15 * basic_salary
# pf = 0.12 * basic_salary
# net_salary = basic_salary + hra + da - pf

# print("Basic Salary:", basic_salary)
# print("HRA:", hra)
# print("DA:", da)
# print("PF:", pf)
# print("Net Salary:", net_salary)
#--------------------------------------------------------------------------------------------------------------------------------


# Question 2 – Student Result
# Problem
# Create variables for marks of five subjects.
# Calculate:
# Total Marks 
# Average Marks 
# Percentage 
# Display all results.
# Hint
# Create five variables 
# Add all marks 
# Divide total by number of subjects 
# Percentage = (Total / Maximum Marks) × 100 
# Logic Hint
# Total
#  ↓
# Average
#  ↓
# Percentage

# Answer:-

# maths= 85
# marathi= 85
# science= 92
# english= 90
# history= 89
# maximum_marks= 100

# total_marks= maths + science + english + history + marathi
# average_marks= total_marks / 5
# percentage= (total_marks / (maximum_marks * 5)) * 100

# print("Total Marks:", total_marks)
# print("Average Marks:", average_marks)
# print("Percentage:", percentage)
#---------------------------------------------------------------------------------------------------------------------------------

# Question 3 – Rectangle Calculator
# Problem
# Create variables for:
# Length 
# Width 
# Calculate:
# Area 
# Perimeter 
# Hint
# Area = Length × Width
# Perimeter = 2 × (Length + Width)
# Logic Hint
# Length
#       \
#        × → Area

# Length + Width
#          ×2 → Perimeter

# Answer:-

# length = 50
# width = 20
# area = length * width
# perimeter = 2 * (length + width)

# print("Length:", length)
# print("Width:", width)
# print("Area:", area)
# print("Perimeter:", perimeter)
# ----------------------------------------------------------------------------------------------------------------------------------

# Question 4 – Petrol Expense Calculator
# Problem
# Create variables for:
# Distance 
# Mileage 
# Petrol Price 
# Calculate:
# Fuel Required 
# Total Expense 
# Hint
# Fuel Required
# Distance
# ---------
# Mileage
# Expense
# Fuel × Petrol Price

# Answer:-

# distance = 100
# mileage = 20
# petrol_price = 80

# fuel_required = distance / mileage
# total_expense = fuel_required * petrol_price

# print("Distance:", distance)
# print("Mileage:", mileage)
# print("Petrol Price:", petrol_price)
# print("Fuel Required:", fuel_required)
# print("Total Expense:", total_expense)

# -----------------------------------------------------------------------------------------------------------------------------------

# Question 5 – GST Calculator
# Problem
# Create a variable for product price.
# Calculate:
# GST (18%) 
# Final Price 
# Hint
# GST
# Price × 18 /100
# Final Price
# Price + GST

# Answer:-

product_price = 1000

gst = product_price * 0.18
final_price = product_price + gst

print("GST:", gst)
print("Final Price:", final_price)
# --------------------------------------------------------------------------------------------------------------------------------------------

# Question 6 – Time Converter
# Problem
# Create a variable storing total seconds.
# Convert it into:
# Hours 
# Minutes 
# Seconds 
# Hint
# Use
# Floor Division (//) 
# Modulus (%) 
# Logic
# Seconds
#    ↓
# Hours

# Remaining Seconds
#       ↓
# Minutes

# Remaining Seconds

# Answer:-
# 
# total_seconds = 36010
# hours = total_seconds // 3600
# remaining_seconds = total_seconds % 3600
# minutes = remaining_seconds // 60
# seconds = remaining_seconds % 60

# print("Hours:", hours)
# print("Minutes:", minutes)
# print("Seconds:", seconds)
# ------------------------------------------------------------------------------------------------------------------------------------

# Question 7 – Currency Converter
# Problem
# Create variables for:
# Amount in INR 
# USD Exchange Rate 
# Convert INR into USD.
# Hint
# USD = INR / Rate

# Answer:-

# inr_amount = 100000
# usd_rate = 95
# usd_amount = inr_amount / usd_rate

# print("INR Amount:", inr_amount)
# print("USD Rate:", usd_rate)
# print("USD Amount:", usd_amount)
# ------------------------------------------------------------------------------------------------------------------------------------

# Question 8 – Cricket Strike Rate
# Problem
# Create variables for:
# Runs 
# Balls Played 
# Calculate Strike Rate.
# Hint
# Strike Rate

# Runs ×100
# ----------
#  Balls

# Answer:-

# runs = 200
# balls_played = 100

# strike_rate = (runs * 100) / balls_played

# print("Strike Rate:", strike_rate)
# -------------------------------------------------------------------------------------------------------------------------------------

# Question 9 – Circle Calculator
# Problem
# Create variables for:
# Radius 
# Pi 
# Calculate:
# Area 
# Circumference 
# Hint
# Area
# π × r²
# Circumference
# 2 × π × r

# Answer:-

# radius = 7
# pi = 3.14
# area = pi * radius ** 2
# circumference = 2 * pi * radius
# print("Area:", area)
# print("Circumference:", circumference)
# --------------------------------------------------------------------------------------------------------------------------------------

# Question 10 – Cube Calculator
# Problem
# Create a variable for side.
# Calculate:
# Volume 
# Total Surface Area 
# Hint
# Volume
# Side³
# Surface Area
# 6 × Side²

# Answer:-

# side = 5

# volume = side ** 3
# surface_area = 6 * side ** 2

# print("Volume:", volume)
# print("Total Surface Area:", surface_area)
# ---------------------------------------------------------------------------------------------------------------------------------------

# Part B – Assignment Operators

# Question 11 – Wallet Balance

# Problem
# Create a variable named balance.
# Perform the following operations:
# Add salary 
# Deduct shopping expense 
# Deduct recharge 
# Add cashback 
# Print balance after every operation.
# Hint
# Use
# +=
# -=

# Answer:-

# balance = 1000
# print("Initial Balance:", balance)

# salary = 5000
# balance += salary
# print("After Adding Salary:", balance)

# shopping_expense = 2000
# balance -= shopping_expense
# print("After Deducting Shopping Expense:", balance)

# recharge = 1000
# balance -= recharge
# print("After Deducting Recharge:", balance)

# cashback = 500
# balance += cashback
# print("After Adding Cashback:", balance)
# ----------------------------------------------------------------------------------------------------------------------------------------

# Question 12 – Bank Account
# Problem
# Create a variable named balance.
# Perform:
# Deposit 
# Withdraw 
# Add Interest 
# Hint
# Keep updating the same variable.

# Answer:-

# balance = 10000

# deposit = 5000
# balance += deposit
# print("After Deposit:", balance)

# withdraw = 2000
# balance -= withdraw
# print("After Withdraw:", balance)

# interest = 500
# balance += interest
# print("After Adding Interest:", balance)
# ----------------------------------------------------------------------------------------------------------------------------------------

# Question 13 – Student Marks Update
# Problem
# Create a variable named marks.
# Perform:
# Add Grace Marks 
# Multiply by Bonus 
# Divide Marks 
# Hint
# Use
# +=
# *=
# /=

# Answer:-

# marks = 80
# grace_marks = 10
# bonus = 1.5
# divide_marks = 2

# marks += grace_marks
# marks *= bonus
# marks /= divide_marks

# print("Updated Marks:", marks)
# ----------------------------------------------------------------------------------------------------------------------------------------

# Question 14 – Inventory Management
# Problem
# Create a variable named stock.
# Update stock after:
# Purchase 
# Sale 
# Damaged Items 
# Hint
# +=
# -=

# Answer:-

# stock = 100
# print("Initial Stock:", stock)

# purchase = 50
# stock += purchase
# print("After Purchase:", stock)

# sale = 30
# stock -= sale
# print("After Sale:", stock)

# damaged_items = 10
# stock -= damaged_items
# print("After Damaged Items:", stock)
# ----------------------------------------------------------------------------------------------------------------------------------------

# Question 15 – Shopping Cart
# Problem
# Create a variable named total.
# Add prices of three products.
# Subtract discount.
# Hint
# Keep updating one variable only.

# Answer:-

# total = 0
# product1 = 100
# product2 = 200
# product3 = 300
# discount = 100

# total += product1
# total += product2
# total += product3
# total -= discount

# print("Total:", total)
# ----------------------------------------------------------------------------------------------------------------------------------------

# Question 16 – Mobile Data Balance
# Problem
# Create a variable named data_balance.
# Perform:
# Data Usage 
# Data Recharge 
# Hint
# Use
# -=
# +=

# Answer:-

# data_balance = 5000
# print("Initial Data Balance:", data_balance)  

# data_usage = 1000
# data_balance -= data_usage
# print("After Data Usage:", data_balance)

# data_recharge = 2000
# data_balance += data_recharge

# print("After Data Recharge:", data_balance)
# -----------------------------------------------------------------------------------------------------------------------------------------

# Question 17 – Population Growth
# Problem
# Create a variable named population.
# Increase population by 10%.
# Hint
# population += population * 10 /100

# Answer:-

# population = 1000

# population += population * 10 / 100

# print("Updated Population:", population)
# -------------------------o--------------------------------------------------------------------------------------------------------------------------------

# Question 18 – Number Transformation
# Problem
# Create a variable named number.
# Perform:
# Add 
# Multiply 
# Floor Divide 
# Modulus 
# Power 
# Hint
# Use
# +=
# *=
# //=
# %=
# **=

# Answer:-

# number = 10
# number += 5
# number *= 2
# number //= 3
# number %= 4
# number **= 2

# print("Final Number:", number)
# -------------------------------------------------------------------------------------------------------------------------------------------------

# Question 19 – Game Score
# Problem
# Create a variable named score.
# Perform:
# Bonus 
# Penalty 
# Double Score 
# Half Score 
# Hint
# Use assignment operators only.

# Answer:-

# score = 100
# score += 50  # Bonus
# score -= 20  # Penalty
# score *= 2   # Double Score
# score /= 2   # Half 

# print("Final Score:", score)
# --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Question 20 – Savings Account
# Problem
# Create a variable named saving.
# Update balance after:
# Deposit 
# Withdrawal 
# Interest 
# Hint
# Use
# +=
# -=

# Answer:-

# saving = 1000
# deposit = 500
# saving += deposit

# withdrawal = 200
# saving -= withdrawal

# interest = 50
# saving += interest 
# ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Part C – Relational Operators

# Question 21 – Compare Two Numbers
# Create two number variables.
# Print the result of:
# Greater Than 
# Less Than 
# Equal To 
# Not Equal To 
# Greater Than Equal To 
# Less Than Equal To 
# Hint
# Store each comparison inside a variable.

# Answer:-

# num1 = 10
# num2 = 20

# greater_than = num1 > num2
# less_than = num1 < num2
# equal_to = num1 == num2
# not_equal_to = num1 != num2
# greater_than_equal_to = num1 >= num2
# less_than_equal_to = num1 <= num2

# print("Greater Than:", greater_than)
# print("Less Than:", less_than)
# print("Equal To:", equal_to)
# print("Not Equal To:", not_equal_to)
# print("Greater Than Equal To:", greater_than_equal_to)
# print("Less Than Equal To:", less_than_equal_to)
# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Question 22 – Compare Student Marks
# Create marks for two students.
# Compare both students using all relational operators.

# Answer:-

# student1_marks = 85
# student2_marks = 90

# greater_than = student1_marks > student2_marks
# less_than = student1_marks < student2_marks
# equal_to = student1_marks == student2_marks
# not_equal_to = student1_marks != student2_marks
# greater_than_equal_to = student1_marks >= student2_marks
# less_than_equal_to = student1_marks <= student2_marks

# print("Greater Than:", greater_than)
# print("Less Than:", less_than)
# print("Equal To:", equal_to)
# print("Not Equal To:", not_equal_to)
# print("Greater Than Equal To:", greater_than_equal_to)
# print("Less Than Equal To:", less_than_equal_to)
# --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Question 23 – Compare Salaries
# Create salary variables for two employees.
# Compare them using all relational operators.

# Answer:-

# employee1_salary = 50000
# employee2_salary = 60000

# greater_than = employee1_salary > employee2_salary
# less_than = employee1_salary < employee2_salary
# equal_to = employee1_salary == employee2_salary
# not_equal_to = employee1_salary != employee2_salary
# greater_than_equal_to = employee1_salary >= employee2_salary
# less_than_equal_to = employee1_salary <= employee2_salary

# print("Greater Than:", greater_than)
# print("Less Than:", less_than)
# print("Equal To:", equal_to)
# print("Not Equal To:", not_equal_to)
# print("Greater Than Equal To:", greater_than_equal_to)
# print("Less Than Equal To:", less_than_equal_to)
# --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Question 24 – Compare Product Prices
# Create prices of two products.
# Compare them.

# Answer:-

# product1_price = 100
# product2_price = 150

# greater_than = product1_price > product2_price
# less_than = product1_price < product2_price
# equal_to = product1_price == product2_price
# not_equal_to = product1_price != product2_price
# greater_than_equal_to = product1_price >= product2_price
# less_than_equal_to = product1_price <= product2_price

# print("Greater Than:", greater_than)
# print("Less Than:", less_than)
# print("Equal To:", equal_to)
# print("Not Equal To:", not_equal_to)
# print("Greater Than Equal To:", greater_than_equal_to)
# print("Less Than Equal To:", less_than_equal_to)
# --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Question 25 – Compare Ages
# Create ages of two people.
# Print all comparison results.

# Answer:-

# person1_age = 25
# person2_age = 30

# greater_than = person1_age > person2_age
# less_than = person1_age < person2_age
# equal_to = person1_age == person2_age
# not_equal_to = person1_age != person2_age 
# greater_than_equal_to = person1_age >= person2_age
# less_than_equal_to = person1_age <= person2_age

# print("Greater Than:", greater_than)
# print("Less Than:", less_than)
# print("Equal To:", equal_to)
# print("Not Equal To:", not_equal_to)
# print("Greater Than Equal To:", greater_than_equal_to)
# print("Less Than Equal To:", less_than_equal_to)
# # -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Question 26 – Compare Heights
# Create height variables.
# Compare them.

# Answer:-

# height1 = 15.5
# height2 = 24.8

# greater_than = height1 > height2
# less_than = height1 < height2  
# equal_to = height1 == height2
# not_equal_to = height1 != height2
# greater_than_equal_to = height1 >= height2
# less_than_equal_to = height1 <= height2

# print("Greater Than:", greater_than)
# print("Less Than:", less_than)
# print("Equal To:", equal_to)
# print("Not Equal To:", not_equal_to)
# print("Greater Than Equal To:", greater_than_equal_to)
# print("Less Than Equal To:", less_than_equal_to)
# --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Question 27 – Compare Cricket Scores
# Create scores of two teams.
# Compare them.

# Answer:-

# score_team1 = 250
# score_team2 = 300

# greater_than = score_team1 > score_team2
# less_than = score_team1 < score_team2
# equal_to = score_team1 == score_team2
# not_equal_to = score_team1 != score_team2
# greater_than_equal_to = score_team1 >= score_team2
# less_than_equal_to = score_team1 <= score_team2

# print("Greater Than:", greater_than)
# print("Less Than:", less_than)
# print("Equal To:", equal_to)
# print("Not Equal To:", not_equal_to)
# print("Greater Than Equal To:", greater_than_equal_to)
# print("Less Than Equal To:", less_than_equal_to)
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Question 28 – Compare Temperatures
# Create morning and afternoon temperatures.
# Compare them.

# Answer:-

# morning_temp = 25.5
# afternoon_temp = 28.0

# greater_than = morning_temp > afternoon_temp
# less_than = morning_temp < afternoon_temp
# equal_to = morning_temp == afternoon_temp
# not_equal_to = morning_temp != afternoon_temp
# greater_than_equal_to = morning_temp >= afternoon_temp
# less_than_equal_to = morning_temp <= afternoon_temp

# print("Greater Than:", greater_than)
# print("Less Than:", less_than)
# print("Equal To:", equal_to)
# print("Not Equal To:", not_equal_to)
# print("Greater Than Equal To:", greater_than_equal_to)
# print("Less Than Equal To:", less_than_equal_to)
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Question 29 – Compare Mobile Prices
# Create prices of two mobile phones.
# Compare them.

# Answer:-

# mobile1_price = 15000
# mobile2_price = 20000

# greater_than = mobile1_price > mobile2_price
# less_than = mobile1_price < mobile2_price
# equal_to = mobile1_price == mobile2_price
# not_equal_to = mobile1_price != mobile2_price
# greater_than_equal_to = mobile1_price >= mobile2_price
# less_than_equal_to = mobile1_price <= mobile2_price

# print("Greater Than:", greater_than)
# print("Less Than:", less_than)
# print("Equal To:", equal_to)
# print("Not Equal To:", not_equal_to)
# print("Greater Than Equal To:", greater_than_equal_to)
# print("Less Than Equal To:", less_than_equal_to)
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Question 30 – Equality Checker
# Create two number variables.
# Print the result of:
# == 
# != 
# > 
# < 
# >= 
# <= 
# Hint
# Every comparison returns either:
# True 
# False

# Answer:-

# num1 = 15
# num2 = 20

# greater_than = num1 > num2
# less_than = num1 < num2
# equal_to = num1 == num2
# not_equal_to = num1 != num2
# greater_than_equal_to = num1 >= num2
# less_than_equal_to = num1 <= num2

# print("Greater Than:", greater_than)
# print("Less Than:", less_than) 
# print("Equal To:", equal_to)
# print("Not Equal To:", not_equal_to)
# print("Greater Than Equal To:", greater_than_equal_to)
# print("Less Than Equal To:", less_than_equal_to)
# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------