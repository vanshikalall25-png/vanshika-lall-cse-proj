DATA_FILE = "patients.txt"
def load_data():
    data = {}
    try:
        with open(DATA_FILE, "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                parts = line.split("|")
                pid = parts[0]
                name = parts[1]
                age = parts[2]
                gender = parts[3]
                history = parts[4]
                visits_raw = parts[5]

                # Parse visits
                visits = []
                if visits_raw:
                    visit_list = visits_raw.split(";")
                    for v in visit_list:
                        if v:
                            d, p = v.split(",")
                            visits.append({"diagnosis": d, "prescription": p})

                data[pid] = {
                    "name": name,
                    "age": age,
                    "gender": gender,
                    "history": history,
                    "visits": visits
                }

    except FileNotFoundError:
        pass

    return data


def save_data(data):
    with open(DATA_FILE, "w") as file:
        for pid, details in data.items():
            visits = ";".join([f"{v['diagnosis']},{v['prescription']}" for v in details["visits"]])
            line = f"{pid}|{details['name']}|{details['age']}|{details['gender']}|{details['history']}|{visits}\n"
            file.write(line)
#Patient Record
def add_patient():
    data = load_data()
    pid = input("Enter Patient ID: ")

    if pid in data:
        print("Patient ID already exists!\n")
        return

    name = input("Enter Name: ")
    age = input("Enter Age: ")
    gender = input("Enter Gender: ")
    history = input("Enter Medical History: ")

    data[pid] = {
        "name": name,
        "age": age,
        "gender": gender,
        "history": history,
        "visits": []
    }

    save_data(data)
    print(" Patient added successfully!\n")


def add_visit():
    data = load_data()
    pid = input("Enter Patient ID: ")

    if pid not in data:
        print(" Patient not found!\n")
        return

    diagnosis = input("Enter Diagnosis: ")
    prescription = input("Enter Prescription: ")

    data[pid]["visits"].append({"diagnosis": diagnosis, "prescription": prescription})
    save_data(data)

    print(" Visit record added successfully!\n")


def view_patient():
    data = load_data()
    pid = input("Enter Patient ID: ")

    if pid not in data:
        print(" Patient not found!\n")
        return

    details = data[pid]
    print("\n Patient Details ")
    print(f"Name       : {details['name']}")
    print(f"Age        : {details['age']}")
    print(f"Gender     : {details['gender']}")
    print(f"History    : {details['history']}")
    print("Visits:")
    for i, v in enumerate(details["visits"], 1):
        print(f"  Visit {i}: Diagnosis: {v['diagnosis']}, Prescription: {v['prescription']}")
    print("\n")


def display_all():
    data = load_data()

    if not data:
        print("No records available!\n")
        return

    print("\n All Patients ")
    for pid, details in data.items():
        print(f"{pid} - {details['name']} - {details['age']} - {details['gender']}")
    print("\n")


# Menu 

def menu():
    while True:
        print("\n Patient Healthcare Record System ")
        print("1. Add Patient")
        print("2. Add Visit Record")
        print("3. View Patient")
        print("4. Display All Patients")
        print("5. Exit")
        
        choice = input("Enter your choice: ")

        if choice == "1":
            add_patient()
        elif choice == "2":
            add_visit()
        elif choice == "3":
            view_patient()
        elif choice == "4":
            display_all()
        elif choice == "5":
            print("Exiting…")
            break
        else:
            print(" Invalid choice!\n")


menu()
