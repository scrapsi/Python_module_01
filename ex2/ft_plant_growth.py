class Plant:
    def __init__(self, name: str = "", height: float = 0.0, age: int = 0,
                 growth: float = 0.0) -> None:
        self._name = name
        self._height = 0.0
        self._age = 0
        self._growth = 0.0
        if (height < 0):
            print(f"{name}: Error, height can't be negative")
        else:
            self._height = height
        if (age < 0):
            print(f"{name}: Error, age can't be negative")
        else:
            self._age = age
        if (growth < 0):
            print(f"{name}: Error, growth can't be negative")
        else:
            self._growth = growth

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")

    def grow(self) -> None:
        self._height = round(self._height + self._growth, 1)

    def age(self) -> None:
        self._age += 1


def ft_plant_growth() -> None:
    print("=== Garden Plant Growth ===")
    rose = Plant("Rose", 25.0, 30, 0.8)
    rose.show()
    start_height = rose._height
    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.grow()
        rose.age()
        rose.show()
    growth = round(rose._height - start_height, 1)
    print(f"Growth this week: {growth}cm")


if __name__ == "__main__":
    ft_plant_growth()
