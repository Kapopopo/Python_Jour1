def display_square(size, char):
  for i in range (size):
    for j in range (size):
      print(char[0], end="");
    print();

display_square(10, "*")