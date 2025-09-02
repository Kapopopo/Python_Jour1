def safe_divide(a, b):
  result = a / b;
  print(result)

try : safe_divide(42,12)
except ZeroDivisionError as err:
  print("Impossible de diviser par 0")