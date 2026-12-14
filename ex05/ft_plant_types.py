class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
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


if __name__ == "__main__":
    pass
