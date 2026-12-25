def add_note(note):
    with open('notes.txt', 'a') as f:
        f.write(f"\n{note}")

def show_note(file_name):
    try:
        with open(file_name, 'r') as f:
            print(f.read())
    except FileNotFoundError:
        print("nothing any file exist's with entered name")

# add_note(input("Please enter info you want to add " ))    
show_note("notes.txt")

# with open('notes.txt', 'a+') as f:
#     f.write("\ngoal : AI Engineering")
#     f.seek(0)
#     print(f.read())
