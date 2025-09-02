def ask_user():
  while (mot := input("Entrez un mot : ")) != "exit":
    print(f'vous avez entré {mot}')

ask_user()