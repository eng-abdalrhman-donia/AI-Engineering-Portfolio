#   try it now - 2:
with open("tiny.txt") as f:
    for line in f:
        print(line)
        print(repr(line))

#   ----------------------------------------

#   try it now - 3:
line = '3,"Smith, John",Poems,12.50'
print(line.split())


#   ----------------------------------------

#   try it now - 4:
import csv
with open('orders.csv') as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)


#   ----------------------------------------

#   try it now - 5:
import sys
print(sys.argv)


#   ----------------------------------------

#   try it now - 6:
try:
    with open('orders.csv') as f:
        reader = csv.reader(f)
        for row in reader:
            print(row)
except FileNotFoundError:
    print("This file is not found")

try:
    print(sys.argv[0])
except IndexError:
    print("No filename was typed")

try:
    float("N/A")
except ValueError:
    print("This is not a number")