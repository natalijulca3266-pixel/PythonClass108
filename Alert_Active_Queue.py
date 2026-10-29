alert_queue = []
while True:
    print("SOC Active Alert Queue")
    print("1. Log New Alert")
    print("2. View Active Queue")
    print("3. Resolve Active Alert")
    print("4. Exit System")
    choice = input("Select option (1-4): ")
    if choice == "1":
        alert = input("Enter threat description:")
        alert_queue.append(alert)
        print("Alert logged successfully.")
    elif choice == "2": 
            print("---Current Pending Alerts---")
            if len(alert_queue) == 0:
                print("No pending alerts at this time.")
            else:
                for index, alert in enumerate(alert_queue, 1):
                    print(f"{index}. {alert}")
    elif choice == "3":
        if alert_queue:
            resolved_threat = alert_queue.pop(0)
            print(f"Resolved alert: {resolved_threat}")
        else:
            print("Queue is empty. No threats to resolve.")
    elif choice == "4":
        print("Exiting system.")
        break
    else:
        print("Invalid option. Please select a valid option (1-4).")







