import os

doc_path = os.path.expanduser("~/StudentRecords") # ito yung path or dito magssave lahat ng student records

if not os.path.exists(doc_path): # ito naman nagccheck kung yung folder na ginawa ko (StudentRecords) ay nag-e-exist
  os.makedirs(doc_path)

print(f"File handler initialized. Documents path set to: {doc_path}")

def register_student(): # dito naman nangyayari yung collecting ng data ng students tapos sina-save siya as file
    print("\n| Register New Student |")
    
    student_no = input("Student No.: ")
    last_name = input("Last Name: ")
    first_name = input("First Name: ")
    middle_initial = input("Middle Initial: ")
    program = input("Program: ")
    age = input("Age: ")
    gender = input("Gender: ")
    birthday = input("Birthday (MM/DD/YYYY): ")
    contact_no = input("Contact No.: ")
    
    data = [
        f"Student No.: {student_no}",
        f"Last Name: {last_name}",
        f"First Name: {first_name}",
        f"Middle Initial: {middle_initial}",
        f"Program: {program}",
        f"Age: {age}",
        f"Gender: {gender}",
        f"Birthday: {birthday}",
        f"Contact No.: {contact_no}"
    ]
    
    file_name = f"{student_no}.txt"
    file_path = os.path.join(doc_path, file_name) # ito naman yung full path kung saan na-save yung record: Folder path + File name
    
    try: # dito ginamitan nung "w" kasi ibig sabihin niyan ay write mode, kumbaga ito yung pinakastarting point ng paggawa o paglagay ng data
        with open(file_path, "w") as f: # with open naman ay automatic na cinoclose yung file kahit magkaroon ng error
            for line in data: # nilo-loop nito yung details na nasa list and nililista siya pababa
                f.write(line + "\n")
        
        print(f"\nSuccessfully saved the record for student {student_no}.")
        
    except Exception as e: # ito naman nagccheck kung sakaling magkaroon ng error or problem habang sinasave yung file
        print(f"\nPlease check your file path. The file did not save. : {e}")

def open_student_record(): # dito naman hinihingi yung student no. para maopen yung data nung student na yun
    print("\n| Open Student Record |")
    
    student_no = input("Enter Student No. you want to open: ")
    
    file_name = f"{student_no}.txt" # dito naman nire-create lang yung file name at path name based dun sa ininput ng user
    file_path = os.path.join(doc_path, file_name)
    
    try:
        with open(file_path, "r") as f: # ginamit naman dito is "r" which means read mode, so babasahin na yung details na nilagay mo dun sa "w" kanina
            print(f"\n| Record for Student No. {student_no} |")
            for line in f: # nilo-loop dito yung mismong file tapos ipprint yung details kada line
                print(line.strip())
            print("")
            
    except FileNotFoundError: # dito naman hinahandle yung error kung sakaling hindi nageexist or wala yung student no na hinahanap
        print("Student record not found.")
    except Exception as e: # ito naman nagccheck kung sakaling magkaroon ng error habang nire-read yung file
        print(f"Something went wrong while accessing the file data: {e}")

def main_menu():
    while True: # dahil sa line na 'to, tuloy tuloy lang yung loop hanggang iinput na ng user ay 3
        print("\nWelcome to Student Record Management System! ")
        print("1. Register Student")
        print("2. Open Student Record")
        print("3. Exit")
        print("")
        
        choice = input("Enter your choice (1-3): ").strip()
        
        # chinecheck dito ano iinput ng user
        if choice == "1": 
            register_student()
            
        elif choice == "2":
            open_student_record()
            
        elif choice == "3": # magpprint na ng goodbye message kung ito iinput ng user
            print("\nFarewell! 'Till next time :)")
            break
            
        else: # ito naman lalabas if ever hindi 1, 2, or 3 ang iinput ng user
            print("\nInvalid choice. Please enter 1, 2, or 3 only.")

if __name__ == "__main__": # ito naman yung block of code na nagccontrol nung mismong code if nirun na natin yung program, 
    main_menu()            # if wala 'to hindi gagana or hindi mageexecute ng ayos yung ginawa nating system      
