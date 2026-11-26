deposit=int(input("Enter the value"))
notes_100=(deposit//100)
print(notes_100)
remaining_notes=deposit%100
print(remaining_notes)
notes_50=remaining_notes//50
print(notes_50)
remaining_notes=remaining_notes%50
print(remaining_notes)
notes_10=remaining_notes//10
print(notes_10)