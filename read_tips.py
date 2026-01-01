import csv

file = open("tips.csv", "r")
reader = csv.reader(file)

header = next(reader) 
row = next(reader)      

print("Tips Dataset Record:")
for i in range(len(header)):
    print(header[i], ":", row[i])

file.close()
