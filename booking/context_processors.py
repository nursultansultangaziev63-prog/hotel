def cart_item_count(request):
    cart = request.session.get("cart", {})
    if not isinstance(cart, dict):
        return {"cart_item_count": 0}

    total = 0
    for quantity in cart.values():
        try:
            total += int(quantity)
        except (TypeError, ValueError):
            continue

    return {"cart_item_count": total}
