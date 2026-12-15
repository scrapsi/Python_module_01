class Plant:
    def __init__(self, name: str = "", height: int = 0,
                 age: int = 0) -> None:
        self._name = name
        self._height = 0
        self._age = 0
        if (height < 0):
            print(f"{name}: Error, height can't be negative")
        else:
            self._height = height
        if (age < 0):
            print(f"{name}: Error, age can't be negative")
        else:
            self._age = age

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._age} days old")


def ft_garden_data() -> None:
    garden = [
        Plant("Rose", 25, 30),
        Plant("Sunflower", 80, 45),
        Plant("Cactus", 15, 120),
    ]
    print("=== Garden Plant Registry ===")
    for plant in garden:
        plant.show()


if __name__ == "__main__":
    ft_garden_data()
