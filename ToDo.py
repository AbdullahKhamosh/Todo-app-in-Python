# Title Display at Program Startup
print(".......To-Do Liste!........")

# Global list for storing all tasks
meine_aufgaben = []


def aufgabeHinzufuegen():
    """
    This function allows the user to
    add multiple tasks sequentially.

    - Entering "done" terminates the process.
    - Empty or overly short inputs are caught.
    - The list is displayed after every valid input.
    """
    while True:
        # Read user input and remove spaces.
        aufgabe = input("Geben Sie eine Aufgabe ein: ").strip()

        # Termination condition
        if aufgabe.lower() == "fertig":
            break

        # Validation: Empty Input
        elif not aufgabe:
            print("Sie haben nichts eingegeben")
            continue

        # Validation: Input too short
        elif len(aufgabe) < 3:
            print("Zu kurze Aufgabe, geben Sie eine gültige Aufgabe ein")
            continue

        # Add task to list
        meine_aufgaben.append(aufgabe)

        # Show current task list (numbered)
        for aufgaben_nummer, aufgabe in enumerate(meine_aufgaben, start=1):
            print(f"{aufgaben_nummer}. {aufgabe}")


def aufgabeEntfernen():
    """
Removes a task from the list.

- The user enters the exact text of the task.
- If found → it is removed.
- If not found → an error message is displayed.
"""
    entferne_aufgabe = input("Welche Aufgabe möchten Sie entfernen: ")

    # Check if task exists
    if entferne_aufgabe in meine_aufgaben:
        meine_aufgaben.remove(entferne_aufgabe)

        # View updated list
        for aufgaben_nummer, aufgabe in enumerate(meine_aufgaben, start=1):
            print(f"{aufgaben_nummer}. {aufgabe}")
    else:
        print("Die Aufgabe ist nicht in der Liste")


def aufgabeAbgeschlossen():
    """
Marks a task as completed.

- The task is removed from the list.
- The completed task is displayed with a strikethrough.
(ANSI escape code for the console)
"""
    erledigte_aufgabe = input("Welche Aufgabe haben Sie abgeschlossen: ")

    # Check if task exists
    if erledigte_aufgabe in meine_aufgaben:
        meine_aufgaben.remove(erledigte_aufgabe)

        # Output with strikethrough (does not work in every console)
        print("Sie haben abgeschlossen \033[9m" + erledigte_aufgabe + "\033[0m")

        # View updated list
        for aufgaben_nummer, aufgabe in enumerate(meine_aufgaben, start=1):
            print(f"{aufgaben_nummer}. {aufgabe}")
    else:
        print("Die Aufgabe ist nicht in der Liste")


def aufgabenAnzeigen():
    """
Displays all current tasks, numbered.
"""
    # If the list is empty, an additional check here would be advisable (optional).
    for aufgaben_nummer, aufgabe in enumerate(meine_aufgaben, start=1):
        print(f"{aufgaben_nummer}. {aufgabe}")


# ============================================
#  Main Program (Menu Control)
#  =============================================

while True:

    try:
        # Display menu and read selection
        auswahl = int(input(
            "Optionen:\n"
            "1. Aufgabe hinzufügen\n"
            "2. Aufgabe entfernen\n"
            "3. Aufgabe als erledigt markieren\n"
            "4. Aufgaben anzeigen\n"
            "5. Beenden\n"
            "Wählen Sie eine Option: "
        ))

    except:
        # Error handling for invalid input (e.g., text instead of a number)
        print("Geben Sie eine Zahl ein, keinen Text")
        continue

    # Catching Invalid Numbers
    if auswahl == 0 or auswahl > 5:
        print("Ungültige Eingabe, geben Sie eine Zahl zwischen 1-5 ein")

    # Process Selection
    if auswahl == 1:
        aufgabeHinzufuegen()
    elif auswahl == 2:
        aufgabeEntfernen()
    elif auswahl == 3:
        aufgabeAbgeschlossen()
    elif auswahl == 4:
        aufgabenAnzeigen()
    elif auswahl == 5:
        print("Programm wird beendet...")
        break


