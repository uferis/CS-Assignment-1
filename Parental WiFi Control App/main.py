# Connection
allMAC = ["46:F7:9B:2A:CC:AA", "CA:2B:D2:E9:A5:F9", "4D:DC:8C:7A:C7:3D", "FA:77:16:FD:D5:D7"]
devices = {
    allMAC[0]: {
        "name": "Rei's Galaxy S21",
        "ip": "192.168.0.101",
        "internet": "allowed"
    },
    allMAC[1]: {
        "name": "Paul's iPhone 13",
        "ip": "192.168.0.102",
        "internet": "allowed"
    },
    allMAC[2]: {
        "name": "Asuka's iPhone 15",
        "ip": "192.168.0.103",
        "internet": "allowed"
    },
    allMAC[3]: {
        "name": "John's Xiaomi 15",
        "ip": "192.168.0.103",
        "internet": "allowed"
    },

}
staticIP = ["192.168.0.2", "192.168.0.3", "192.168.0.4", "192.168.0.5"]

# ----- User Interface -----
def logIn():
    username = input("Username: ")  # "admin6769"
    password = input("Password: ")  # "6742069"
    if username == "admin6769" and password == "6742069":
        app()
    else:
        print("Wrong username or password, try again")
        logIn()

def app():
    indexIP = 0

    print("")
    print(" -- Parental Wi-Fi control -- ")

    print("")
    print("To which name/names would you like to assign a Static IP?")
    print(f"Choices: {devices[allMAC[0]]["name"]}, {devices[allMAC[1]]["name"]}, {devices[allMAC[2]]["name"]}, {devices[allMAC[3]]["name"]}")
    assign = input("Your choice: ")
    indexIP = AssignStaticIP(assign, indexIP) # calling a function
    #print(indexIP)

    print("")
    print("Whose device do you want to block from or allow internet access?")
    print(f"Choices: {devices[allMAC[0]]["name"]}, {devices[allMAC[1]]["name"]}, {devices[allMAC[2]]["name"]}, {devices[allMAC[3]]["name"]}")
    controlledDevice = input("Your choice: ")
    Controller(controlledDevice)

    print("")
    print("Do more?")
    con = input("(Y/n): ")
    if con == "Y":
        con1 = input("Manage IPs or Control Access: ")
        if con1 == "Manage IPs":
            assign = input("Your choice: ")
            indexIP = AssignStaticIP(assign, indexIP)
        elif con1 == "Control Access":
            controlledDevice = input("Your choice: ")
            Controller(controlledDevice)
        else:
            return
    else:
        print("Goodbye.")


def AssignStaticIP(device, index):
    if index > 3:
        return print("You are out of Static IPs")

    if device == devices[allMAC[0]]["name"]:
        mac = allMAC[0]
        oldIP = devices[mac]["ip"]
        devices[mac]["ip"] = staticIP[index]
        index += 1
        print(f"Successfully changed from {oldIP} to {devices[mac]["ip"]}")

    elif device == devices[allMAC[1]]["name"]:
        mac = allMAC[1]
        oldIP = devices[mac]["ip"]
        devices[mac]["ip"] = staticIP[index]
        index += 1
        print(f"Successfully changed from {oldIP} to {devices[mac]["ip"]}")


    elif device == devices[allMAC[2]]["name"]:
        mac = allMAC[2]
        oldIP = devices[mac]["ip"]
        devices[mac]["ip"] = staticIP[index]
        index += 1
        print(f"Successfully changed from {oldIP} to {devices[mac]["ip"]}")


    elif device == devices[allMAC[3]]["name"]:
        mac = allMAC[3]
        oldIP = devices[mac]["ip"]
        devices[mac]["ip"] = staticIP[index]
        index += 1
        print(f"Successfully changed from {oldIP} to {devices[mac]["ip"]}")

    else:
        print("Name is not recognized")
        AssignStaticIP(device, index)

    print("Do you want to assign more Static IPs?")
    ans = input("(Y/n): ")
    if ans == "Y":
        assign = input("Your choice: ")
        AssignStaticIP(assign, index)
    else:
        return index

def Controller(device):
    if device == devices[allMAC[0]]["name"]:
        ans1 = input("Block or Allow: ")
        if ans1 == "Block":
            devices[allMAC[0]]["internet"] = "blocked"
            print("Blocked successfully")
        elif ans1 == "Allow":
            devices[allMAC[0]]["internet"] = "allowed"
            print("Allowed successfully")
        showInfo(allMAC[0])

    elif device == devices[allMAC[1]]["name"]:
        ans1 = input("Block or Allow: ")
        if ans1 == "Block":
            devices[allMAC[1]]["internet"] = "blocked"
            print("Blocked successfully")
        elif ans1 == "Allow":
            devices[allMAC[1]]["internet"] = "allowed"
            print("Allowed successfully")
        showInfo(allMAC[1])

    elif device == devices[allMAC[2]]["name"]:
        ans1 = input("Block or Allow: ")
        if ans1 == "Block":
            devices[allMAC[2]]["internet"] = "blocked"
            print("Blocked successfully")
        elif ans1 == "Allow":
            devices[allMAC[2]]["internet"] = "allowed"
            print("Allowed successfully")
        showInfo(allMAC[2])

    elif device == devices[allMAC[3]]["name"]:
        ans1 = input("Block or Allow: ")
        if ans1 == "Block":
            devices[allMAC[3]]["internet"] = "blocked"
            print("Blocked successfully")
        elif ans1 == "Allow":
            devices[allMAC[3]]["internet"] = "allowed"
            print("Allowed successfully")
        showInfo(allMAC[3])

    else:
        print("Name is not recognized")

    print("Do more?")
    ans = input("(Y/n): ")
    if ans == "Y":
        assign = input("Your choice: ")
        Controller(device)
    else:
        return

def showInfo(mac):
    print("")
    print(f"{devices[mac]["name"]}\n{devices[mac]["ip"]}\n{devices[mac]["internet"]}")
    print("")
# App start
logIn()
