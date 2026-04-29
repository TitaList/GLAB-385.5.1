
# 385.5.2 Event Management System
from datetime import datetime, date

# Allocation of memory for temporary database
events = {}

def add_event():
    event_name = input('Enter the event name: ')
    date_input = input('Enter the event date (YYYY-MM-DD): ')

    # Error handling block for date formatting
    try:
        # Convert string into a datetime object and strip the time
        event_date = datetime.strptime(date_input, '%Y-%m-%d').date()
    except ValueError:
        print('❌ Invalid date format. Please use YYYY-MM-DD.')
        return 
    
    # Store in dictionary
    events[event_name] = event_date
    print(f'🎉 Success! Added "{event_name}" to events.')


def get_event_date(tup):
    """Helper function to return the date from an (event_name, event_date) tuple."""
    return tup[1]


def list_events():
    if not events:
        print('\n🚨 No upcoming events found. 🚨')
        return

    print('\n🌟🌟 Upcoming Events! 🌟🌟')

    # Sort events by date using the helper function
    sorted_events = sorted(events.items(), key=get_event_date)

    # Loop over sorted list and calculate days remaining
    for e_name, e_date in sorted_events:
        today = date.today()
        days_remaining = (e_date - today).days

        if days_remaining < 0:
            status = f"Passed {abs(days_remaining)} days ago"
        elif days_remaining == 0:
            status = "TODAY!"
        else:
            status = f"{days_remaining} days until event!!"

        print(f'🍾 {e_name} - {e_date} - {status}')


def delete_event():
    event_to_delete = input('Enter name of event to delete: ')

    # Use the 'in' keyword to check if key is in dictionary
    if event_to_delete in events:
        del events[event_to_delete]
        print(f'✅ Successfully Deleted: {event_to_delete}')
    else:
        print('❌ Event not found. Please check your spelling and capitalization.')


def main():
    while True:
        print('\n📝 Event Management System 📝')
        print('1. Add Event')
        print('2. List Events')
        print('3. Delete Event')
        print('4. Quit')

        choice = input('Enter your choice: ')

        if choice == "1":
            add_event()
        elif choice == "2":
            list_events()
        elif choice == "3":
            delete_event()
        elif choice == "4":
            print('🛑 Program has been closed. Goodbye!')
            break
        else:
            print('⚠️ Invalid option. Please enter a number between 1 and 4.')


if __name__ == '__main__':
    main()