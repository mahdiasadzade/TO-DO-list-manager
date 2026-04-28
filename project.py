import csv
import datetime
import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "tasks.csv")


def main():
    while True:
        print("""
            1. Create New Task | 2. Delete Tasks | 3. Edit Tasks | 4. View Tasks | 5. Complete Task | 6. Exit
              """)
        try:
            menu = int(input("What you want? 1 to 6: "))
            if menu == 1:
                create()

            elif menu == 2:
                view()
                choosen = input("Please choose the ID that you want to delete: ")
                delete(choosen)

            elif menu == 3:
                view()
                choosen = input("Please choose the ID that you want to edit: ")
                edit(choosen)

            elif menu == 4:
                view()
            
            elif menu == 5:
                view()
                choosen = input("Please Select the ID that you Complete it: ")
                complete(choosen)

            elif menu == 6:
                break
            else:
                print("Please choose between 1 and 6")

        except ValueError as e:
            print(f"Please Enter your selection correct, '{e}'")


def create():
    title = input("Title Of your Tasks: ")
    description = input("Description Of your Tasks: ")
    check = True
    while check:
        try:
            target_day = int(input("Target Day Of your Tasks: "))
            check = False
        except Exception as e:
            print(f"Please enter num: {e}")

    file_exists = os.path.isfile(FILE_PATH)
    new_id = get_next_id()
    today = datetime.date.today()
    due_date = today + datetime.timedelta(days=target_day)
    with open(FILE_PATH, "a", newline="") as f:
        writer = csv.writer(f)

        if not file_exists:
            writer.writerow([
                "ID",
                "Title",
                "Description",
                "Time Created",
                "Target Day",
                "Due Date",
                "Status"
            ])

        writer.writerow([
            new_id,
            title,
            description,
            today,
            target_day,
            due_date,
            "Pending"
        ])


def get_next_id():
    if not os.path.isfile(FILE_PATH):
        return 1

    with open(FILE_PATH, "r") as f:
        reader = csv.reader(f)
        rows = list(reader)

        if len(rows) <= 1:
            return 1

        last_row = rows[-1]
        last_id = int(last_row[0])

        return last_id + 1


def delete(choosen):
    lines = reader()
    try:
        choosen = int(choosen)
    except:
        print("Value Error")

    if isinstance(choosen, int):
        last_chance = input("Are you sure? (y for continue): ").lower()
        if last_chance == "y":
            new_lines = []
            found = False

            for line in lines:
                if int(line["ID"]) == choosen:
                    found = True
                    continue

                new_lines.append(line)

            if found:
                with open(FILE_PATH, "w", newline="") as f:
                    fieldnames = [
                        "ID",
                        "Title",
                        "Description",
                        "Time Created",
                        "Target Day",
                        "Due Date",
                        "Status"
                    ]

                    writer = csv.DictWriter(f, fieldnames=fieldnames)
                    writer.writeheader()
                    writer.writerows(new_lines)

                print("Task deleted successfully.")

            else:
                print("Task with this ID not found.")

        else:
            print("Delete canceled.")
    else:
        print("Please Enter your ID Correct!")


def edit(choosen):
    try:
        choosen = int(choosen)
    except:
        print("Value Error")
    print("""1. Edit Title
2. Edit Description
3. Edit Target Day
4. Back
""")
    
    try:
        menu = int(input("Please Select What you want to Edit "))
    except:
        print("number isn't correct!")
    if menu == 1:
        edit_field(choosen, "Title")

    elif menu == 2:
        edit_field(choosen, "Description")
    
    elif menu == 3:
        edit_field(choosen, "Target Day")

    elif menu == 4:
        print("Going Back")

    else:
        print("Isn't correct")


def edit_field(choosen, field):
    lines = reader()
    new_lines = []
    found = False
    for line in lines:
        if choosen == int(line['ID']):
            found = True
            if field == "Title":
                old_title = line['Title']
                new_title = input(f"Please Enter the new Title. The Old one is '{old_title}' ")
                line["Title"] = new_title

            elif field == "Description":
                old_desc = line['Description']
                new_desc = input(f"Please Enter the new Description. The Old one is '{old_desc}' ")
                line["Description"] = new_desc
            
            elif field == "Target Day":
                old_trg_day = line['Target Day']
                time_created = datetime.datetime.strptime(line["Time Created"],"%Y-%m-%d").date()
                check = True
                while check:
                    try:
                        new_trg_day = int(input(f"Please Enter the new Target Day. The Old one is '{old_trg_day}' "))
                        check = False
                    except:
                        print("Please Enter Num")
                line["Due Date"] = time_created + datetime.timedelta(days=new_trg_day)
                line["Target Day"] = new_trg_day
        new_lines.append(line)
        
    if found:
        with open(FILE_PATH, "w", newline="") as f:
            fieldnames = [
                "ID",
                "Title",
                "Description",
                "Time Created",
                "Target Day",
                "Due Date",
                "Status"
            ]

            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(new_lines)

        print("Task updated successfully.")

    else:
        print("Task with this ID not found.")


def view():
    lines = reader()
    for line in lines:
                print(f"""
            Task: {line['ID']}
            Title: {line['Title']}
            Desc: {line['Description']}
            Time Created: {line['Time Created']}
            Target Day: {line['Target Day']}
            Due Date: {line['Due Date']}
            Status: {line['Status']}""")


def complete(choosen):
    lines = reader()
    try:
        choosen = int(choosen)
    except:
        print("Value Error")    

    new_lines = []
    found = False
    for line in lines:
        if choosen == int(line["ID"]):
            found = True
            line['Status'] = "Done"
        new_lines.append(line)

    if found:
        with open(FILE_PATH, "w", newline="") as f:
            fieldnames = [
                "ID",
                "Title",
                "Description",
                "Time Created",
                "Target Day",
                "Due Date",
                "Status"
            ]

            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(new_lines)

        print("Task Completed successfully.")

    else:
        print("Task with this ID not found.")


def reader():
    if not os.path.isfile(FILE_PATH):
        return []

    with open(FILE_PATH, "r") as f:
        reader = csv.DictReader(f)
        return list(reader)


if __name__ == "__main__":
    main()