import pandas as pd
import os
from datetime import datetime
CSVFILE = "internships.csv"
def initialize_csv():
    if not os.path.exists(CSVFILE):
        df = pd.DataFrame(columns=["Company", "Role", "AppliedDate", "Status"])
        df.to_csv(CSVFILE, index=False)
        print("Initialized new internship tracker.")
        

def add_entry():
    company = input("Company: ")
    role = input("Role: ")
    applied_date = input("Applied Date (YYYY-MM-DD): ")
    status = input("Status (Applied / Interviewed / Selected / Rejected): ")

    new_entry = pd.DataFrame([[company, role, applied_date, status]],
                             columns=["Company", "Role", "AppliedDate", "Status"])
    new_entry.to_csv(CSVFILE, mode='a', index=False, header=not os.path.exists(CSVFILE))
    print("Entry added successfully!")

def view_all():
    df = pd.read_csv(CSVFILE)
    print("\nAll Applications:")
    print(df)

def filterbystatus():
    status=input("enter status to filter (applied/interviewed/selected/rejected):")
    df = pd.read_csv(CSVFILE)
    filtered = df[df["Status"].str.lower() == status.lower()]
    print(filtered)

def show_summary():
    df = pd.read_csv(CSVFILE)
    print("\nApplication Summary by Status:")
    print(df["Status"].value_counts())

    df["AppliedDate"] = pd.to_datetime(df["AppliedDate"],errors="coerce")
    print("\nDate Range:")
    print("Earliest:", df["AppliedDate"].min().strftime("%Y-%m-%d"))
    print("Latest:", df["AppliedDate"].max().strftime("%Y-%m-%d"))

def main():
    initialize_csv()
    while True:
        print("\n--- Internship Tracker ---")
        print("1. Add new application")
        print("2. View all")
        print("3. Filter by status")
        print("4. Show summary")
        print("5. Exit")
        choice = input("Choose an option (1-5): ")

        if choice == '1':
            add_entry()
        elif choice == '2':
            view_all()
        elif choice == '3':
            filterbystatus()
        elif choice == '4':
            show_summary()
        elif choice == '5':
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")
if __name__ == "__main__":
    main()


