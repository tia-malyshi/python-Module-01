class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = 0.0
        self.set_height(height)
        self._age = 0
        self.set_age(age)

    def set_height(self, h: float) -> bool:
        if h >= 0:
            self._height = h
            return True
        print(f"{self.name}: Error, height can't be negative")
        print("Height update rejected.")
        return False

    def get_height(self) -> float:
        return self._height

    def set_age(self, a: int) -> bool:
        if 0 <= a:
            self._age = a
            return True
        else:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected.")
            return False

    def get_age(self) -> int:
        return self._age

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._age} days old")


def ft_garden_security() -> None:
    plant1 = Plant("Rose", 15.0, 10)
    print("=== Garden Security System ===")
    print("Plant created:", end=" ")
    plant1.show()
    print()
    if plant1.set_height(25):
        print(f"Height updated: {plant1.get_height()}cm")
    if plant1.set_age(30):
        print(f"Age updated: {plant1.get_age()} days")
    print()
    plant1.set_height(-30)
    plant1.set_age(-5)
    print()
    print("Current state:", end=" ")
    plant1.show()


if __name__ == "__main__":
    ft_garden_security()
