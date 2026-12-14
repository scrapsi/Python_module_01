class Plant:
    class Stats:
        def __init__(self) -> None:
            pass

        def add_grow(self) -> None:
            pass

        def add_age(self) -> None:
            pass

        def add_show(self) -> None:
            pass

        def display(self) -> None:
            pass

    def __init__(self, name: str, height: float, age: int) -> None:
        pass

    @staticmethod
    def is_older_than_year(age: int) -> bool:
        pass

    @classmethod
    def anonymous(cls) -> "Plant":
        pass

    def show(self) -> None:
        pass

    def grow(self) -> None:
        pass

    def age(self) -> None:
        pass

    def set_height(self, height: float) -> None:
        pass

    def set_age(self, age: int) -> None:
        pass

    def get_height(self) -> float:
        pass

    def get_age(self) -> int:
        pass


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int,
                 color: str) -> None:
        pass

    def bloom(self) -> None:
        pass

    def show(self) -> None:
        pass


class Tree(Plant):
    class TreeStats(Plant.Stats):
        def __init__(self) -> None:
            pass

        def add_shade(self) -> None:
            pass

        def display(self) -> None:
            pass

    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        pass

    def produce_shade(self) -> None:
        pass

    def show(self) -> None:
        pass


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str) -> None:
        pass

    def grow(self) -> None:
        pass

    def age(self) -> None:
        pass

    def show(self) -> None:
        pass


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int,
                 color: str) -> None:
        pass

    def bloom(self) -> None:
        pass

    def show(self) -> None:
        pass


def display_stats(plant: Plant) -> None:
    pass


if __name__ == "__main__":
    pass
