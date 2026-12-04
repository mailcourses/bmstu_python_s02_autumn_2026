from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from typing import Any, Generator, Literal, NewType, TYPE_CHECKING
from typing import Protocol, runtime_checkable


type UserData = dict[str, str | int]
type OptUserData = UserData | None
type CityName = Literal["MSK", "SP"]


@dataclass
class User:
    user_id: str
    name: str
    age: int
    city: CityName

    def __bool__(self) -> bool:
        return bool(self.user_id)


@dataclass
class Person(User):
    pass


def fetch_url(user_id: str) -> UserData:
    return {
        "user_id": user_id,
        "name": "steve",
        "age": 99,
    }


def get_user_data(user: User) -> OptUserData:
    if not user:
        return None

    data = fetch_url(user.user_id)
    return data


def run_user() -> None:
    user1 = User("steve", "steve", 99, "MSK")
    data1 = get_user_data(user1)
    print(f"{user1=} got {data1=}")

    user2 = User("tom", "tom", 88, "SP")
    data2: OptUserData = get_user_data(user2)
    print(f"{user2=} got {data2=}")

    user3 = Person("bob", "tom", 77, "MSK")
    data3 = get_user_data(user3)
    print(f"{user3=} got {data3=}")

    user4 = Person("", "", 0, "SP")
    data4 = get_user_data(user4)
    print(f"{user4=} got {data4=}")


################

Celsium = NewType("Celsium", float)
Fareng = NewType("Fareng", float)


def convert_celsium_to_fareng(temp: Celsium) -> Fareng:
    return Fareng(temp * 9 / 5 + 32)


def get_max_temp(temps: Iterable[Celsium]) -> Celsium | None:
    if not temps:
        return None

    return max(temps)


def get_first_temp(temps: Sequence[Celsium]) -> Celsium | None:
    if not temps:
        return None

    return temps[0]


def gen_temps(temp: Celsium) -> Generator[Celsium, None, str]:
    yield temp
    val = yield Celsium(temp + 10)
    yield Celsium(temp - 10)

    return "finish"


def run_temp() -> None:
    temp1 = Celsium(-40)
    fareng1 = convert_celsium_to_fareng(temp1)
    print(f"{temp1=}, {fareng1=}, {type(temp1)=}, {type(fareng1)=}")

    temp2 = Celsium(36.6)
    fareng2 = convert_celsium_to_fareng(temp2)
    print(f"{temp2=}, {fareng2=}, {type(temp2)=}, {type(fareng2)=}")

    temps1 = [Celsium(36.6), Celsium(100.0), Celsium(-10)]
    max_temp1 = get_max_temp(temps1)
    print(f"{max_temp1=}")

    temps2: tuple[Celsium, ...] = (Celsium(36.6), Celsium(100.0), Celsium(-10))
    max_temp2 = get_max_temp(temps2)
    print(f"{max_temp2=}")

    temps3 = gen_temps(Celsium(15))
    max_temp3 = get_max_temp(temps3)
    print(f"{max_temp3=}")

    temps4: list[Celsium] = []
    max_temp4 = get_max_temp(temps4)
    print(f"{max_temp4=}")

    ###########

    temps1 = [Celsium(36.6), Celsium(100.0), Celsium(-10)]
    first_temp1 = get_first_temp(temps1)
    print(f"{first_temp1=}")

    temps2 = (Celsium(36.6), Celsium(100.0), Celsium(-10))
    first_temp2 = get_first_temp(temps2)
    print(f"{first_temp2=}")

    # temps3 = gen_temps(Celsium(15))
    # first_temp3 = get_first_temp(temps3)
    # print(f"{first_temp3=}")

    temps4 = []
    first_temp4 = get_first_temp(temps4)
    print(f"{first_temp4=}")


###############

@runtime_checkable
class Predictable(Protocol):
    def predict(self, data: str) -> float:
        pass


class RandomTree:
    def predict(self, data: str) -> float:
        return 0.42


class FakeParamRandomTree:
    def predict(self, data: list[int]) -> float:
        return 0.42


class FakeRetRandomTree:
    def predict(self, data: str) -> str:
        return "0.42"


def predict_value(model: Predictable, data: Any) -> float:
    return model.predict(data)


# T = TypeVar("T")

def get_first_item[T](items: Sequence[T]) -> T | None:
    if not items:
        return None

    return items[0]


def run_protocol() -> None:
    res1 = predict_value(RandomTree(), "qwerty")
    print(f"RandomTree, {res1=}")

    # res2 = predict_value(FakeParamRandomTree(), [1, 2])
    # print(f"FakeParamRandomTree, {res2=}")
    #
    # res3 = predict_value(FakeRetRandomTree(), "qwerty")
    # print(f"FakeRetRandomTree, {res3=}")

    for obj in (
        RandomTree(), FakeParamRandomTree(), FakeRetRandomTree(), User("a", "a", 1, "MSK")
    ):
        print(f"{obj=}, {isinstance(obj, Predictable)=}, {issubclass(obj.__class__, Predictable)=}")

    #######

    temps1 = [Celsium(36.6), Celsium(100.0), Celsium(-10)]
    first_temp1: float | None = get_first_item(temps1)
    print(f"{first_temp1=}")

    temps2 = (Fareng(36.6), Fareng(100.0), Fareng(-10))
    # first_temp2: Celsium | None = get_first_item(temps2)
    first_temp2 = get_first_item(temps2)
    print(f"{first_temp2=}")

    temps3 = [10, 20, 15]
    first_temp3 = get_first_item(temps3)
    print(f"{first_temp3=}")


def run() -> None:
    print("\n=============\n")
    print(f"{TYPE_CHECKING=}")

    run_user()
    print("\n-------------\n")

    run_temp()
    print("\n-------------\n")

    run_protocol()
    print("\n-------------\n")
    print("ok")


if __name__ == "__main__":
    run()
