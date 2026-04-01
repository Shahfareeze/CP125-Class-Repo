#SHAHFAREEZE BIN RAMLEE


import csv 

#Section 1
def calculate_average (input_file):
    f1 = open (input_file, "r", newline= "")

    bmi_reader = csv.reader(f1)

    next(bmi_reader)

    bmi_result = []
    content = []

    for elemen in bmi_reader:
        content.append(elemen)
        bmi_result.append(float(elemen[1]))

    average = sum(bmi_result)/len(bmi_result)

    f1.close()

    print(content)
    return average

#Section 2
def import_data(data, output_file):

    f1 = open(output_file, "a+", newline="")

    output = csv.writer(f1)
    output.writerows(f"{data}")

    f1.close()

    return 



result = calculate_average("lab_test_3/bmi.csv")
print(f"Average of height: {result}")


outcome = import_data(["Male", 167, 100, 29.2], "lab_test_3/bmi.csv")
print(outcome)