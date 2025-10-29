# Okoro & Sons Lottery Validation Program

def validate_lottery_entries(entries):
    """
    entries: a list of dictionaries, each with keys: 'name', 'nin', 'ticket_number'
    Example:
        [
            {"name": "John Doe", "nin": "12345678901", "ticket_number": "T001"},
            {"name": "Jane Doe", "nin": "10987654321", "ticket_number": "T002"},
            {"name": "John Doe", "nin": "12345678901", "ticket_number": "T003"},
        ]
    """

    # Track seen NINs
    seen_nins = set()
    # Track duplicates
    duplicate_nins = set()

    # Check for duplicates
    for entry in entries:
        nin = entry['nin']
        if nin in seen_nins:
            duplicate_nins.add(nin)
        else:
            seen_nins.add(nin)

    # Filter out invalid (duplicate) entries
    valid_entries = [e for e in entries if e['nin'] not in duplicate_nins]

    print("\n===== LOTTERY VALIDATION REPORT =====")
    if duplicate_nins:
        print("❌ Disqualified NINs (multiple tickets found):")
        for nin in duplicate_nins:
            print(" -", nin)
    else:
        print("✅ No duplicates found. All entries are valid!")

    print("\n✅ Valid Participants:")
    for v in valid_entries:
        print(f" - {v['name']} (NIN: {v['nin']}, Ticket: {v['ticket_number']})")

    return valid_entries


# Example usage:
entries = [
    {"name": "John Doe", "nin": "12345678901", "ticket_number": "T001"},
    {"name": "Jane Doe", "nin": "10987654321", "ticket_number": "T002"},
    {"name": "John Doe", "nin": "12345678901", "ticket_number": "T003"},
    {"name": "Paul Smith", "nin": "56789012345", "ticket_number": "T004"},
]

validate_lottery_entries(entries)
