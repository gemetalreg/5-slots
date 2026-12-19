import sys


class User:
    def __init__(self, name, email, password):
        self.name = name
        self.email = email
        self.password = password


class SlotUser:
    __slots__ = ("name", "email", "password")

    def __init__(self, name, email, password):
        self.name = name
        self.email = email
        self.password = password


COUNT = 100_000

# Одни и те же строки передаются всем объектам, чтобы сравнить
# прежде всего память, занимаемую самими объектами и их полями.
users = [
    User("Иван", "ivan@example.com", "secret")
    for _ in range(COUNT)
]

slot_users = [
    SlotUser("Иван", "ivan@example.com", "secret")
    for _ in range(COUNT)
]

# Размер списка и объектов. У User отдельно учитываем __dict__:
# sys.getsizeof(user) его не включает.
user_memory = sys.getsizeof(users) + sum(
    sys.getsizeof(user) + sys.getsizeof(user.__dict__)
    for user in users
)

slot_user_memory = sys.getsizeof(slot_users) + sum(
    sys.getsizeof(user)
    for user in slot_users
)

print(f"User:     {user_memory / 1024 / 1024:.2f} MiB")
print(f"SlotUser: {slot_user_memory / 1024 / 1024:.2f} MiB")
print(f"Экономия: {(1 - slot_user_memory / user_memory) * 100:.1f}%")