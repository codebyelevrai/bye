appName = "Bye Polyglot"
version = "2.0"
number = 42
message = "Hello from Bye!"
pi = 3.14159
doubled = "number * 2;"
delay = "0;"
i = "0;"
counter = "0;"

print("=" * 60)
print("PYTHON")
print("=" * 60)
print(f"Message: {message}")
print(f"Nombre: {number}")
print(f"Carré de {number}: {number ** 2}")
print(f"Pi: {pi:.5f}")

# Liste et compréhension
squares = [i**2 for i in range(1, 11)]
print(f"Carrés 1-10: {squares}")