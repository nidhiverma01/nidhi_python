#this is a mini project of bank record management system

import pandas as pd
import numpy as np

#getting data from csv file
#converting data to numpy array
#and printing the array
filename =('bank records.csv')

got_data= pd.read_csv('bank records.csv')

print("Data loaded successfully.")
print("\nCurrent Records:")


#function to add a new record by employee
def add_record():
    global got_data
    name = input("Enter the name of the customer: ")
    account_number = got_data['account no.'].max() + 1 if not got_data.empty else 1001
    s_no = got_data['s.no'].max() + 1 if not got_data.empty else 1
    balance = float(input("Enter the initial balance: "))

    #checking if the account already exists
    if account_number in got_data['account no.'].values:
        print("Account already exists.")
        
    else:
        #adding the new row to the dataframe
        new_row = pd.DataFrame({
            's.no': [s_no],
            'name': [name],
            'account no.': [account_number],
            'balance': [balance]
        } ,columns=got_data.columns)

        #appending the new row to the existing dataframe
        got_data = pd.concat([got_data, new_row], ignore_index=True)
        got_data.to_csv('bank records.csv', index=False)
        print("New record added successfully.")


        print ("\n Updated Records:")


# to drop any entry (by name)
def delete_entry_by_name():
    global got_data
    name_input = input("Enter the name to delete: ").strip().lower()

    # Make a lowercase version of 'name' column for case-insensitive match
    got_data ['name_lower'] =got_data ['name'].str.strip().str.lower()

    if name_input in got_data['name_lower'].values:
        got_data =got_data[got_data['name_lower'] != name_input].reset_index(drop=True)
        got_data['s.no'] = range(1, len(got_data) + 1)  # Rearrange s.no
        got_data .drop(columns=['name_lower'], inplace=True)  # Remove helper column
        got_data .to_csv(filename, index=False)
        print(f" Record with name '{name_input}' deleted.")
    else:
        print(" No record found with that name.")
        
    print(got_data)



def update_balance_by_name():
    global got_data
    name_input = input("Enter customer name to update balance: ").strip().lower()

    # Clean up column names just in case
    got_data.columns = got_data.columns.str.strip().str.lower()

    if 'name' not in got_data.columns:
        print("'name' column not found.")
        return

    # Match names case-insensitively
    matched = got_data[got_data['name'].str.strip().str.lower() == name_input]

    if not matched.empty:
        print("📋 Current record:")
        print(matched)

        new_balance = input("Enter new balance: ").strip()

        if new_balance.replace('.', '', 1).isdigit():
            new_balance = float(new_balance)
            got_data.loc[got_data['name'].str.strip().str.lower() == name_input, 'balance'] = new_balance
            got_data.to_csv(filename, index=False)
            print(" Balance updated for", name_input.title())
        else:
            print(" Invalid balance.")
    else:
        print(" No matching name found.")
    print(got_data)

while True :

    print("\n🧾 BANK RECORD MANAGEMENT SYSTEM")
    print("1. Add new record")
    print("2. Delete a record")
    print("3. View  entry")
    print("4. Update balance")  # 👈 New Option
    print("5. Exit")

    choice = input("Enter your choice (1-5): ").strip()

    if choice == '1':
        add_record()
    elif choice == '2':
        delete_entry_by_name()  # or by s.no
    elif choice == '3':
       print(got_data)
    elif choice == '4':
        update_balance_by_name()
    elif choice== '5':
        print("👋 Exiting program. Goodbye!")
        break

    else:
        print(" Invalid choice. Please enter 1–5.")
