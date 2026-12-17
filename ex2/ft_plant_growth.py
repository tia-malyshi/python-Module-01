class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age_in_days = age

    def grow(self, x: float) -> None:
        self.height += x

    def age(self) -> None:
        self.age_in_days += 1

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age_in_days} days old")


def ft_plant_growth() -> None:
    plant1 = Plant("Rose", 25.0, 30)
    print("=== Garden Plant Growth ===")
    plant1.show()
    initial_height: float = plant1.height
    x = 0.8
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        plant1.grow(x)
        plant1.age()
        plant1.show()
    week_growth = plant1.height - initial_height
    print(f"Growth this week: {week_growth:.1f}cm")


if __name__ == "__main__":
    ft_plant_growth()
