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
        else:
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

    def grow(self) -> None:
        self.set_height(self._height + 2.1)

    def age(self) -> None:
        self.set_age(self._age + 1)

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self._age} days old")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str):
        super().__init__(name, height, age,)
        self.color = color
        self.has_bloomed = False

    def bloom(self) -> None:
        self.has_bloomed = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self.has_bloomed is False:
            print(f" {self.name} has not bloomed yet")
        else:
            print(f" {self.name} is blooming beautifully!")


class Tree(Plant):
    def __init__(
            self,
            name: str,
            height: float,
            age: int,
            trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(
            f"Tree {self.name} now produces a shade of {self._height}cm"
            f" long  and {self.trunk_diameter}cm wide."
        )

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(
            self,
            name: str,
            height: float,
            age: int,
            harvest_season: str,
    ) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = 0.0

    def grow(self) -> None:
        super().grow()
        self.nutritional_value += 0.5

    def age(self) -> None:
        super().age()
        self.nutritional_value += 0.5

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value:g}")


def main() -> None:
    plant1 = Flower("Rose", 15.0, 10, "red")
    plant2 = Tree("Oak", 200.0, 365, 5.0)
    plant3 = Vegetable("Tomato", 5.0, 10, "April")

    print("=== Garden Plant Types ===")
    print("=== Flower")
    plant1.show()
    print(f"[asking the {plant1.name.lower()} to bloom]")
    plant1.bloom()
    plant1.show()
    print()
    print("=== Tree")
    plant2.show()
    print(f"[asking the {plant2.name.lower()} to produce shade]")
    plant2.produce_shade()
    print()
    print("=== Vegetable")
    plant3.show()
    days = 20
    print(f"[make the {plant3.name.lower()} grow and age for {days} days]")
    for i in range(days):
        plant3.age()
        plant3.grow()
    plant3.show()


if __name__ == "__main__":
    main()
