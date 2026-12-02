import json

json_filename = "coviddata.json"
print(f"Reading local file: {json_filename}...")

with open(json_filename, "r", encoding="utf-8") as file:
    json_object = json.load(file)

countries_list = json_object["Countries"]

headers = list(countries_list[0].keys())

output_filename = "countries.csv"
with open(output_filename, "w", encoding="utf-8") as file:
    header_line = ",".join(headers)
    file.write(header_line + "\n")

    for country in countries_list:
        row_values = []

        for header in headers:
            value = country[header]

            if value is None:
                value = ""
            else:
                value = str(value)

            if value.isdigit():
                row_values.append(value)
            else:
                row_values.append(f'"{value}"')

        row_line = "|".join(row_values)
        file.write(row_line + "\n")

print(f"Succeffully converted JSON to {output_filename} locally!")
