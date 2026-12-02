import csv

csv_filename = "countries.csv"
print(f"Reading data to compute metrics: {csv_filename}...\n")

total_confirmed = 0
total_deaths = 0
total_recovered = 0

with open(csv_filename, "r", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter="|")

    headers = next(reader)

    for row in reader:
        if len(row) < 10:
            continue

        tot_conf = row[4].replace("", '')
        tot_dth = row[6].replace("", '')
        tot_recv = row[8].replace("", '')

        total_confirmed += int(tot_conf) if tot_conf.isdigit() else 0
        total_deaths += int(tot_dth) if tot_dth.isdigit() else 0
        total_recovered += int(tot_recv) if tot_recv.isdigit() else 0

print("================================================")
print("            GLOBAL COVID DATA TOTALS            ")
print("          April 21, 2020:  12:08pm EDT           ")
print("================================================")
print(f"        TOTAL CONFIRMED CASES: {total_confirmed:,}")
print(f"              TOTAL DEATHS: {total_deaths:,}")
print(f"            TOTAL RECOVERIES: {total_recovered:,}")
print("================================================")