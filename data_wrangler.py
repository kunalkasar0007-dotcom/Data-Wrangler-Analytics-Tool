"""
Data Wrangler Analytics Tool
============================
A beginner-friendly Python Data Structures Mini-Project that cleans messy
raw user records, removes duplicates, analyzes email domains, and prints
a formatted analytics report using core Python data structures.
"""


def print_section(title):
    """Print a clearly labeled section header for readable terminal output."""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)


def main():
    # =========================================================================
    # CONFIG TUPLE & TUPLE UNPACKING
    # =========================================================================
    # Store immutable application settings in a CONFIG tuple and unpack it
    CONFIG = ("Data Wrangler Analytics Tool", "1.0", 25, "active")
    tool_name, app_version, age_threshold, target_status = CONFIG

    # =========================================================================
    # SECTION 1: RAW DATASET (MESSY USER RECORDS)
    # =========================================================================
    # Each string follows the format: "Name, Email, Department, Age, Status"
    # Notice the extra spaces, inconsistent capitalization, duplicate users,
    # and some banned/disposable email domains.
    raw_records = [
        "  henry patel , HENRY.PATEL@yahoo.com , sales , 30 , ACTIVE ",
        "  alice johnson , ALICE.JOHNSON@company.com , engineering , 26 , ACTIVE ",
        "bob smith, bob.smith@gmail.com, Marketing, 31, active",
        "  CAROL   DAVIS , carol.davis@tempmail.org , Sales , 29 , Inactive ",
        "alice johnson , alice.johnson@company.com , Engineering , 26 , active",  # Duplicate
        "david lee , David.Lee@outlook.com , engineering , 24 , active",
        "  eva martinez , EVA.MARTINEZ@company.com , operations , 34 , Active ",
        "frank wilson, frank.wilson@spammail.com, marketing, 27, active",
        "  BOB SMITH , bob.smith@gmail.com , marketing , 31 , ACTIVE ",  # Duplicate
        "grace kim , grace.kim@company.com , Engineering , 28 , inactive",
    ]

    print_section("1. RAW INPUT DATA")
    print(f"Tool: {tool_name} v{app_version} | Age Threshold: >{age_threshold} | Target Status: {target_status}")
    print(f"Total raw records loaded: {len(raw_records)}")
    for idx, record in enumerate(raw_records, start=1):
        print(f"  {idx}. {record!r}")

    # =========================================================================
    # SECTION 2: STRING CLEANING (strip, split, lower, title) & DEDUPLICATION
    # =========================================================================
    # We clean each raw string using:
    # - strip(): removes leading and trailing whitespace
    # - split(","): breaks the string into separate fields
    # - title(): converts names and departments to Title Case
    # - lower(): normalizes email addresses and status to lowercase
    cleaned_records = []
    seen_emails = set()
    duplicates_removed = 0

    for record in raw_records:
        # Split the raw string by comma into 5 parts
        parts = record.strip().split(",")

        # Clean each individual field using strip(), title(), and lower()
        # " ".join(part.split()) also collapses accidental double spaces inside names
        name = " ".join(parts[0].strip().split()).title()
        email = parts[1].strip().lower()
        department = parts[2].strip().title()
        age = int(parts[3].strip())
        status = parts[4].strip().lower()

        # Remove duplicate users by checking if the normalized email was already seen
        if email in seen_emails:
            duplicates_removed += 1
            continue

        seen_emails.add(email)
        # Store each cleaned user as an immutable tuple
        user_tuple = (name, email, department, age, status)
        cleaned_records.append(user_tuple)

    print_section("2. CLEANED & DEDUPLICATED USERS")
    print(f"Duplicate records removed: {duplicates_removed}")
    print(f"Unique cleaned users: {len(cleaned_records)}\n")
    for user in cleaned_records:
        print(f"  - {user}")

    # =========================================================================
    # SECTION 3: LISTS, LIST COMPREHENSIONS & LIST METHODS
    # =========================================================================
    # List comprehension for users with valid email address format (contains '@' and domain '.')
    valid_email_users = [
        user
        for user in cleaned_records
        if "@" in user[1] and "." in user[1].split("@")[-1]
    ]

    # Use list comprehensions to extract and filter data from cleaned_records
    all_names = [user[0] for user in valid_email_users]
    active_users = [user for user in valid_email_users if user[4] == target_status]
    active_names = [user[0] for user in active_users]

    # Demonstrate list methods: append(), sort(), and remove()
    # 1. append(): add a new manually verified user name to a copy of names
    managed_names = all_names.copy()
    managed_names.append("Ivy Chen")

    # 2. sort(): sort the names alphabetically in-place
    managed_names.sort()

    # 3. remove(): remove a specific placeholder or demo entry if needed
    managed_names.remove("Ivy Chen")

    print_section("3. LIST OPERATIONS & LIST COMPREHENSIONS")
    print(f"Users with valid email format (list comprehension): {len(valid_email_users)}")
    print(f"All unique user names (unsorted): {all_names}")
    print(f"Sorted unique user names (using sort()): {managed_names}")
    print(f"Active users count: {len(active_names)}")
    print(f"Active user names (list comprehension): {active_names}")

    # =========================================================================
    # SECTION 4: TUPLES, TUPLE UNPACKING, count() & index()
    # =========================================================================
    # Create a tuple of all user departments (immutable sequence)
    departments_tuple = tuple(user[2] for user in cleaned_records)

    # Tuple count() and index() methods on CONFIG and departments_tuple
    config_active_count = CONFIG.count("active")
    config_threshold_index = CONFIG.index(25)
    engineering_count = departments_tuple.count("Engineering")
    first_marketing_index = departments_tuple.index("Marketing")

    print_section("4. TUPLES, UNPACKING, count() & index()")
    print(f"CONFIG tuple: {CONFIG}")
    print(f"Count of 'active' in CONFIG (using count()): {config_active_count}")
    print(f"Index of 25 in CONFIG (using index()): {config_threshold_index}")
    print(f"Departments tuple: {departments_tuple}")
    print(f"Number of users in 'Engineering' (using count()): {engineering_count}")
    print(f"First position of 'Marketing' (using index()): {first_marketing_index}")
    print("\nUnpacked User Records:")

    # Tuple unpacking in a loop
    for name, email, department, age, status in cleaned_records:
        print(
            f"  Name: {name:<15} | Dept: {department:<11} | "
            f"Age: {age} | Status: {status:<8} | Email: {email}"
        )

    # =========================================================================
    # SECTION 5: SETS, UNIQUE DOMAINS, BANNED DOMAINS & SET OPERATIONS
    # =========================================================================
    # Extract unique email domains using a set comprehension
    unique_domains = {email.split("@")[1] for _, email, _, _, _ in cleaned_records}

    # Define banned (disposable/spam) domains and trusted corporate/standard domains
    banned_domains = {"tempmail.org", "spammail.com", "fakeinbox.net"}
    trusted_domains = {"company.com", "gmail.com", "outlook.com"}

    # Set operations:
    # 1. Intersection (&): banned domains actually found in our dataset
    flagged_domains = unique_domains & banned_domains

    # 2. Difference (-): safe domains from our dataset that are NOT banned
    allowed_domains = unique_domains - banned_domains

    # 3. Union (|): all unique domains across both our dataset and banned list
    all_known_domains = unique_domains | banned_domains

    # 4. Symmetric Difference (^): domains in either unique_domains or trusted_domains,
    #    but not in both (shows non-standard or unused trusted domains)
    domain_mismatch = unique_domains ^ trusted_domains

    # Filter out users whose email domain is in the banned_domains set
    valid_users = [
        user for user in cleaned_records if user[1].split("@")[1] not in banned_domains
    ]
    blocked_users = [
        user for user in cleaned_records if user[1].split("@")[1] in banned_domains
    ]

    print_section("5. SETS & EMAIL DOMAIN ANALYSIS")
    print(f"Unique email domains in dataset : {sorted(unique_domains)}")
    print(f"Banned domains watchlist        : {sorted(banned_domains)}")
    print(f"Flagged banned domains (&)      : {sorted(flagged_domains)}")
    print(f"Allowed user domains (-)        : {sorted(allowed_domains)}")
    print(f"All known domains union (|)     : {sorted(all_known_domains)}")
    print(f"Trusted vs dataset diff (^)     : {sorted(domain_mismatch)}")
    print(f"Blocked users (banned domain)   : {[u[0] for u in blocked_users]}")
    print(f"Valid users remaining           : {len(valid_users)}")

    # =========================================================================
    # SECTION 6: DICTIONARIES, COMPREHENSIONS & FORMATTED REPORT (.items())
    # =========================================================================
    # Dictionary mapping valid user names to their ages
    user_ages = {}
    for name, _, _, age, _ in valid_users:
        user_ages[name] = age

    # Dictionary comprehension mapping user names to True if age > 25, otherwise False
    age_over_25 = {
        name: (True if age > 25 else False) for name, age in user_ages.items()
    }

    # Build a dictionary mapping each valid user's email to their profile details
    user_directory = {
        email: {
            "name": name,
            "department": department,
            "age": age,
            "status": status,
        }
        for name, email, department, age, status in valid_users
    }

    # Extract valid departments to compute department headcounts via dict comprehension
    valid_departments = [department for _, _, department, _, _ in valid_users]
    department_counts = {
        dept: valid_departments.count(dept) for dept in sorted(set(valid_departments))
    }

    # Dictionary comprehension for status summary (active vs inactive valid users)
    valid_statuses = [status for _, _, _, _, status in valid_users]
    status_summary = {
        state: valid_statuses.count(state) for state in sorted(set(valid_statuses))
    }

    # Print formatted analytics report using dictionary .items()
    print_section("6. FORMATTED ANALYTICS REPORT (USING .items())")

    print("--- User Ages & Over-25 Check ---")
    for name, age in user_ages.items():
        print(f"  {name:<16} : Age {age:<3} | Over 25: {age_over_25[name]}")

    print("\n--- Over 25 Flag Summary (Dict Comprehension) ---")
    for name, is_over_25 in age_over_25.items():
        print(f"  {name:<16} : {is_over_25}")

    print("\n--- Department Breakdown ---")
    for department, count in department_counts.items():
        print(f"  {department:<15} : {count} valid user(s)")

    print("\n--- Account Status Summary ---")
    for status, count in status_summary.items():
        print(f"  {status.title():<15} : {count} valid user(s)")

    print("\n--- Valid User Directory ---")
    print(f"  {'Name':<16} {'Department':<13} {'Age':<5} {'Status':<10} {'Email'}")
    print("  " + "-" * 72)
    for email, info in user_directory.items():
        print(
            f"  {info['name']:<16} {info['department']:<13} "
            f"{info['age']:<5} {info['status'].title():<10} {email}"
        )

    print("\n" + "=" * 60)
    print("  Report Generation Complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
