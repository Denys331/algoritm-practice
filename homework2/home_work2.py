READ = 1
WRITE = 2
EXECUTE = 4

user_permissions = 0
print(f"Початковий стан: {user_permissions} ({bin(user_permissions)})")

user_permissions = user_permissions | READ | WRITE
print(f"Після надання READ та WRITE: {user_permissions} ({bin(user_permissions)})")

can_execute = bool(user_permissions & EXECUTE)
print(f"can_execute: {can_execute}")

user_permissions = user_permissions & ~WRITE
print(f"Після вилучення WRITE: {user_permissions} ({bin(user_permissions)})")

user_permissions = user_permissions ^ READ
print(f"Після перемикання READ: {user_permissions} ({bin(user_permissions)})")
