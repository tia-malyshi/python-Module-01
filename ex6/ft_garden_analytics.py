class Plant:
    class Statistics:
        def __init__(self) -> None:
            self._grow_count = 0
            self._aging_count = 0
            self._show_count = 0

        def count_grow_call(self) -> None:
            self._grow_count += 1

        def count_aging_call(self) -> None:
            self._aging_count += 1

        def count_show_call(self) -> None:
            self._show_count += 1

        def show(self) -> None:
            print(
                f"Stats: {self._grow_count} grow,"
                f" {self._aging_count} age,"
                f" {self._show_count} show"
            )

    def __init__(
            self,
            name: str,
            height: float,
            age: int
    ) -> None:
        self.name = name
        self._height = 0.0
        self.set_height(height)
        self._age = 0
        self.set_age(age)
        self._stats = Plant.Statistics()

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

    @staticmethod
    def age_verification(age: int) -> bool:
        return age > 365

    @classmethod
    def create_unknown(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    def grow(self, amount: float) -> None:
        self.set_height(self._height + amount)
        self._stats.count_grow_call()

    def age(self, days: int) -> None:
        self.set_age(self._age + days)
        self._stats.count_aging_call()

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self._age} days old")
        self._stats.count_show_call()

    def show_statistics(self) -> None:
        self._stats.show()


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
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


class Seed(Flower):
    def __init__(
            self,
            name: str,
            height: float,
            age: int,
            color: str,
            seeds: int = 0
    ) -> None:
        super().__init__(name, height, age, color)
        self.seeds = seeds

    def bloom(self) -> None:
        super().bloom()
        self.seeds += 42

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.seeds}")


class Tree(Plant):
    class Stats(Plant.Statistics):
        def __init__(self) -> None:
            super().__init__()
            self._shadow_count = 0

        def count_shadow_call(self) -> None:
            self._shadow_count += 1

        def show(self) -> None:
            super().show()
            print(f" {self._shadow_count} shade")

    def __init__(
            self,
            name: str,
            height: float,
            age: int,
            trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self._stats: Tree.Stats = Tree.Stats()

    def produce_shade(self) -> None:
        self._stats.count_shadow_call()
        print(
            f"Tree {self.name} now produces a shade of {self._height}cm long"
            f" and {self.trunk_diameter}cm wide."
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

    def grow(self, amount: float) -> None:
        super().grow(amount)
        self.nutritional_value += 0.5

    def age(self, days: int) -> None:
        super().age(days)
        self.nutritional_value += 0.5

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value:g}")


def statistics_output(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.show_statistics()


def main() -> None:
    rose = Flower("Rose", 15.0, 10, "red")
    oak = Tree("Oak", 200.0, 365, 5.0)
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    unknown = Plant.create_unknown()

    print("=== Garden statistics ===")
    print("=== Check year-old")
    x = 30
    y = 400
    print(f"Is {x} days more than a year? -> {Plant.age_verification(x)}")
    print(f"Is {y} days more than a year? -> {Plant.age_verification(y)}")
    print()
    print("=== Flower")
    rose.show()
    statistics_output(rose)
    print(f"[asking the {rose.name.lower()} to grow and bloom]")
    rose.grow(8)
    rose.bloom()
    rose.show()
    statistics_output(rose)
    print()
    print("=== Tree")
    oak.show()
    statistics_output(oak)
    print(f"[asking the {oak.name.lower()} to produce shade]")
    oak.produce_shade()
    statistics_output(oak)
    print()
    print("=== Seed")
    sunflower.show()
    print(f"[make {sunflower.name.lower()} to grow, age and bloom]")
    sunflower.grow(30)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    statistics_output(sunflower)

    print()
    print("=== Anonymous")
    unknown.show()
    statistics_output(unknown)


if __name__ == "__main__":
    main()
