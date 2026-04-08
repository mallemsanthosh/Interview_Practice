# Imports

from faker import Faker as Faker
import uuid
import random
import csv
import datetime


## Method to generate the row and columns and random data
def generate_file(file_name, row_count, columns):
    rows = []
    for row in range(row_count):
        row_data = {}
        for column_name in columns:
            if column_name.lower() == "id":
                row_data[column_name] = str(uuid.uuid4())
            elif column_name.lower() == "first_name":
                row_data[column_name] = Faker().first_name()
            elif column_name.lower() == "last_name":
                row_data[column_name] = Faker().last_name()
            elif column_name.lower() == "email":
                row_data[column_name] = row_data["first_name"][0] + row_data["last_name"] + "@test_example.com"
            elif column_name.lower() == "phone":
                row_data[column_name] = Faker().phone_number()
            elif column_name.lower() == "address":
                row_data[column_name] = Faker().address().replace(",", " ").replace("\n", " ")
            elif column_name.lower() == "city":
                row_data[column_name] = Faker().city()
            elif column_name.lower() == "state":
                row_data[column_name] = Faker().state()
            elif column_name.lower() == "country":
                row_data[column_name] = Faker().country()
            elif column_name.lower() == "zipcode":
                row_data[column_name] = Faker().zipcode()
            elif column_name.lower() == "salary":
                row_data[column_name] = Faker().pydecimal(left_digits=5, right_digits=2)
            elif column_name.lower() == "department":
                row_data[column_name] = Faker().job().replace(",", " ").replace("\n", " ")
            elif column_name.lower() == "manager":
                row_data[column_name] = Faker().name()
            elif column_name.lower() == "hired_date":
                row_data[column_name] = str(Faker().date_this_month())
            elif column_name.lower() == "job_title":
                row_data[column_name] = row_data["department"]
            elif column_name.lower() == "job_description":
                row_data[column_name] = Faker().paragraph().replace(",", " ").replace("\n", " ")
            elif column_name.lower() == "job_location":
                row_data[column_name] = row_data["city"]
            else:
                row_data[column_name] = Faker().pystr(min_chars=5, max_chars=10)
        rows.append(row_data)
    with open(file_name, 'w', newline='') as f:
        # Use the keys from the first dictionary as fieldnames
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())

        # Optional: Write the header row
        writer.writeheader()

        # Write the list of objects
        writer.writerows(rows)

column_names = ["id","first_name","last_name","email","phone","address","city","state","country","zipcode","salary","department","manager","hired_date","job_title","job_description","job_location"]
for i in range(1,50):
    file_name=f'F:\\documentfiles\\santhosh\\Programmings\\Pyspark\\Interview_Practice\\Input_folder\\sample_data_Test{i}_{datetime.datetime.now().strftime("%Y%m%d%H%M%S")}.csv'
    row_count = random.randint(1,10)
    print(f"count -F{i} Generating file {file_name} with {row_count} rows")
    generate_file(file_name,row_count,column_names)
    print(f"File {file_name} created with {row_count} rows")