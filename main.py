with open("sample.log") as file:
    for number, line in enumerate(file, start=1):
        print(number, line.strip())