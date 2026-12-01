"""A tiny shop checkout: a demo program for GitBodh Lab.

It builds a cart, applies a discount and prints a receipt, so the run page
shows real output and a call trace with nested function calls.
"""

from shop.cart import Cart
from shop.pricing import apply_discount, tax


def build_cart() -> Cart:
    cart = Cart()
    cart.add("Notebook", 120.0, qty=3)
    cart.add("Pen", 15.0, qty=10)
    cart.add("Backpack", 899.0)
    return cart


def checkout(cart: Cart, coupon: str) -> float:
    subtotal = cart.subtotal()
    discounted = apply_discount(subtotal, coupon)
    total = discounted + tax(discounted)
    print(f"Subtotal: Rs {subtotal:.2f}")
    print(f"After coupon {coupon}: Rs {discounted:.2f}")
    print(f"Total with 18% GST: Rs {total:.2f}")
    return total


def main() -> None:
    cart = build_cart()
    for line in cart.lines():
        print(line)
    checkout(cart, "STUDENT10")


if __name__ == "__main__":
    main()
