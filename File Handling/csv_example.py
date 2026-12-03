import csv
import pandas
with open("Real estate.csv",newline = '')as csvfile:
    data = csv.reader(csvfile , delimiter = ',')
    for row in data:
        print(row)