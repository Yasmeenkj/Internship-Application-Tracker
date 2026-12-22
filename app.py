import sqlite3

db = sqlite3.connect("applications.db")
db.execute("""
    CREATE TABLE IF NOT EXISTS applications (
        id INTEGER PRIMARY KEY,
        company TEXT NOT NULL,
        role TEXT NOT NULL,
        status TEXT NOT NULL
    )
""")
db.commit()

while True:
    print("\n--- Internship Tracker ---")
    print("1. Add an application")
    print("2. View applications")
    print("3. Update a status")
    print("4. Filter by status")
    print("5. Exit")
    choice = input("Choose a number: ").strip()

    if choice == "1":
        company = input("Company name: ").strip()
        role = input("Role: ").strip()
        if company and role:
            db.execute(
                "INSERT INTO applications (company, role, status) VALUES (?, ?, ?)",
                (company, role, "Applied")
            )
            db.commit()
            print("Application saved.")
        else:
            print("Enter both a company name and a role.")

    elif choice in ("2", "4"):
        if choice == "4":
            status = input("Status to filter by: ").strip()
            rows = db.execute(
                "SELECT * FROM applications WHERE LOWER(status) = LOWER(?)",
                (status,)
            ).fetchall()
        else:
            rows = db.execute("SELECT * FROM applications").fetchall()

        if not rows:
            print("No applications found.")
        for app_id, company, role, status in rows:
            print(f"{app_id}. {company} | {role} | {status}")

    elif choice == "3":
        app_id = input("Application ID: ").strip()
        status = input("New status: ").strip()
        if app_id.isdigit() and status:
            result = db.execute(
                "UPDATE applications SET status = ? WHERE id = ?",
                (status, int(app_id))
            )
            db.commit()
            print("Status updated." if result.rowcount else "ID not found.")
        else:
            print("Enter a valid ID and status.")

    elif choice == "5":
        db.close()
        break

    else:
        print("Choose a number from 1 to 5.")