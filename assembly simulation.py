errorList = []
memoryList = []
for memoriesRefreshed in range(0, 10, 1):
    memoryList.append(0)

memoryList_clear = memoryList
programRunning = True

while programRunning is True:

    print("Which function do you want to use?", end="")
    func = input("CLRMEM | LOAD | SUB | ADD | EXIT \n")

    if func == "CLRMEM":
        errorList = []
        errorList.append("NO ERROR")
        memoryList = memoryList_clear
        print(errorList, ":", memoryList)

    elif func == "LOAD":
        errorList = []
        adress_value = input("Write (adress, value): ")
        adress_value.split(",")
        adress = adress_value[0]
        value = adress_value[1]
        if adress.isdigit() is False:
            errorList.append("INVALID ADRESS")
        if type(value) != int:
            errorList.append("NOT A NUMBER")
        else:
            errorList.append("NO ERROR")
            memoryList[adress] = value
        print(errorList, ":", memoryList)

    elif func == "SUB":
        errorList = []
        adress_value = input("Write (adress, adress): ")
        adress_value.split(",")
        adress1 = adress_value[0]
        adress2 = adress_value[1]
        if adress1.isdigit() is False:
            errorList.append("INVALID ADRESS")
        if adress2.isdigit() is False:
            errorList.append("INVALID ADRESS")
        else:
            errorList.append("NO ERROR")
            memoryList[adress1] = memoryList[adress1] - memoryList[adress2]
        print(errorList, ":", memoryList)

    elif func == "ADD":
        errorList = []
        adress_value = input("Write (adress, adress): ")
        adress_value.split(",")
        adress1 = adress_value[0]
        adress2 = adress_value[1]
        if adress1.isdigit() is False:
            errorList.append("INVALID ADRESS")
        if adress2.isdigit() is False:
            errorList.append("INVALID ADRESS")
        else:
            errorList.append("NO ERROR")
            memoryList[adress1] = memoryList[adress1] + memoryList[adress2]
        print(errorList, ":", memoryList)

    elif func == "EXIT":
        print("Thanks for using my program!")
        programRunning = False

    else:
        errorList = []
        errorList.append("UNKNOWN INSTUCTION")
        print(errorList, ":", memoryList)
