from dataclasses import dataclass, field


@dataclass
class Item:
    name: str
    price: float
    qty: int = 1

    def total(self) -> float:
        return self.price * self.qty


@dataclass
class Cart:
    items: list[Item] = field(default_factory=list)

    def add(self, name: str, price: float, qty: int = 1) -> None:
        self.items.append(Item(name, price, qty))

    def subtotal(self) -> float:
        return sum(item.total() for item in self.items)

    def lines(self) -> list[str]:
        return [f"{i.qty} x {i.name:<10} Rs {i.total():>8.2f}" for i in self.items]
