import os
import shutil
import re
from datetime import datetime


# ================= USER CLASS =================

class User:

    def __init__(self, username, password):
        self.username = username
        self.password = password



# ================= DIARY ENTRY CLASS =================

class DiaryEntry:

    def __init__(self, date, title, content, mood):
        self.date = date
        self.title = title
        self.content = content
        self.mood = mood


    def convert_to_text(self):

        return f"""
DATE: {self.date}
TITLE: {self.title}
MOOD: {self.mood}
CONTENT: {self.content}
-----------------------------
"""



# ================= DIARY CLASS =================

class Diary:

    def __init__(self, username):

        self.username = username
        self.file_name = username + "_diary.txt"



    # Add Diary Entry

    def add_entry(self):

        try:

            date = input("Enter date (DD-MM-YYYY): ")
            title = input("Enter title: ")
            content = input("Write your diary: ")
            mood = input("Enter your mood: ")


            entry = DiaryEntry(
                date,
                title,
                content,
                mood
            )


            with open(self.file_name, "a") as file:

                file.write(entry.convert_to_text())


            print("\nDiary entry saved successfully")


        except Exception as e:

            print("Error:", e)




    # View Diary Entries

    def view_entries(self):

        try:

            if os.path.exists(self.file_name):

                with open(self.file_name, "r") as file:

                    data = file.read()

                    if data:

                        print("\nYour Diary Entries")
                        print(data)

                    else:

                        print("Diary is empty")

            else:

                print("No diary found")


        except Exception as e:

            print("Error:", e)




    # Search Entry

    def search_entry(self):

        try:

            keyword = input("Enter keyword to search: ")


            with open(self.file_name,"r") as file:

                data = file.read()


                if keyword.lower() in data.lower():

                    print("\nEntry Found")
                    print(data)

                else:

                    print("No matching entry found")


        except FileNotFoundError:

            print("Diary file not found")




    # Update Diary

    def update_entry(self):

        try:

            date = datetime.now().strftime("%d-%m-%Y")

            title = input("Enter new title: ")
            content = input("Enter new content: ")
            mood = input("Enter mood: ")


            entry = DiaryEntry(
                date,
                title,
                content,
                mood
            )


            with open(self.file_name,"w") as file:

                file.write(entry.convert_to_text())


            print("Diary updated successfully")


        except Exception as e:

            print("Error:",e)




    # Delete Diary

    def delete_entry(self):

        try:

            if os.path.exists(self.file_name):

                os.remove(self.file_name)

                print("Diary deleted successfully")

            else:

                print("Diary does not exist")


        except Exception as e:

            print(e)




    # Mood Tracker

    def mood_tracker(self):

        try:

            moods = {}


            with open(self.file_name,"r") as file:

                lines = file.readlines()



            for line in lines:

                if line.startswith("MOOD"):

                    mood = line.split(":")[1].strip()


                    if mood in moods:

                        moods[mood] += 1

                    else:

                        moods[mood] = 1



            print("\nMood Report")

            for mood,count in moods.items():

                print(mood,":",count,"times")



        except Exception:

            print("No mood data available")




    # Backup

    def backup(self):

        try:

            shutil.copy(
                self.file_name,
                "backup_"+self.file_name
            )


            print("Backup created successfully")


        except Exception:

            print("No diary available")





# ================= PASSWORD VALIDATION =================


def validate_password(password):


    if len(password) < 8:

        return False,"Password must have minimum 8 characters"


    if not re.search("[A-Z]",password):

        return False,"Password must contain uppercase letter"



    if not re.search("[a-z]",password):

        return False,"Password must contain lowercase letter"



    if not re.search("[0-9]",password):

        return False,"Password must contain a number"



    if not re.search("[@#$%^&*!]",password):

        return False,"Password must contain special character"



    return True,"Strong Password"





# ================= REGISTER =================


def register():

    username = input("Create username: ")


    while True:


        password = input("Create password: ")


        valid,message = validate_password(password)



        if valid:

            break

        else:

            print(message)



    with open("users.txt","a") as file:


        file.write(
            username+","+password+"\n"
        )



    print("Registration successful")






# ================= LOGIN =================


def login():


    username = input("Enter username: ")

    password = input("Enter password: ")



    try:


        with open("users.txt","r") as file:


            users = file.readlines()



        for user in users:


            saved_username,saved_password = user.strip().split(",")



            if username == saved_username and password == saved_password:


                print("Login successful")

                return username



        print("Invalid username or password")



    except FileNotFoundError:


        print("No registered users")





# ================= MAIN PROGRAM =================


def main():


    while True:


        print("""
=============================
 SMART DIGITAL DIARY
=============================

1. Register
2. Login
3. Exit

""")


        choice = input("Enter choice: ")



        if choice == "1":


            register()



        elif choice == "2":


            user = login()



            if user:


                diary = Diary(user)



                while True:


                    print("""
---------------------------
1. Add Diary Entry
2. View Entries
3. Search Entry
4. Update Entry
5. Delete Diary
6. Mood Tracker
7. Backup Diary
8. Logout
---------------------------
""")


                    option = input("Enter option: ")



                    if option == "1":

                        diary.add_entry()



                    elif option == "2":

                        diary.view_entries()



                    elif option == "3":

                        diary.search_entry()



                    elif option == "4":

                        diary.update_entry()



                    elif option == "5":

                        diary.delete_entry()



                    elif option == "6":

                        diary.mood_tracker()



                    elif option == "7":

                        diary.backup()



                    elif option == "8":

                        print("Logged out")

                        break



                    else:

                        print("Invalid option")




        elif choice == "3":


            print("Thank you for using Digital Diary")

            break



        else:


            print("Invalid choice")





main()
