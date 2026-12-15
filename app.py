# app.py

def main():
	print("Welcome to Note App")
	notes = []


	while True:
		note = input("Enter a note (leave empty to finish): ")
		if note == "":
			break
		notes.append(note) 

	if notes:
		print("You added the following notes:")
		for n in notes:
			print(f"- {n}")
	else:
		print("No notes were added")

if __name__ == "__main__":
	main()
