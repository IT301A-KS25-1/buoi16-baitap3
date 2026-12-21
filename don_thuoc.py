"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book


def parse_items(text):
    """List (mã thuốc, số lượng) từ chuỗi kiểu "PARA x2, VITC x1"."""
    result = []
    seen = set()

    for part in text.split(","):
        part = part.strip()
        pieces = part.split()

        if len(pieces) != 2:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        code = pieces[0].upper()
        quantity_text = pieces[1]

        if not (2 <= len(code) <= 8 and code.isalnum()):
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        if len(quantity_text) < 2 or quantity_text[0].lower() != "x" or not quantity_text[1:].isdigit():
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        quantity = int(quantity_text[1:])

        if quantity < 1 or quantity > 10:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        if code in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {code}")

        seen.add(code)
        result.append((code, quantity))

    return result


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    phone = "".join(phone_text.split())

    if len(phone) != 10 or not phone.isdigit() or not phone.startswith("0"):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")

    items = parse_items(items_text)

    order_id = f"DT{book['next']:04d}"

    book["orders"][order_id] = {
        "phone": phone,
        "items": items
    }

    book["by_phone"].setdefault(phone, []).append(order_id)
    book["next"] += 1

    return order_id


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""
    phone = "".join(phone_text.split())
    order_ids = book["by_phone"].get(phone, [])

    if not order_ids:
        raise ValueError(f"Khách {phone} chưa có đơn")

    return order_ids.copy()


def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    order_ids = orders_of(book, phone_text)
    totals = {}

    for order_id in order_ids:
        items = book["orders"][order_id]["items"]

        for code, quantity in items:
            totals[code] = totals.get(code, 0) + quantity

    best_code = None
    best_quantity = 0

    for code, quantity in totals.items():
        if quantity > best_quantity:
            best_code = code
            best_quantity = quantity

    return best_code, best_quantity


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    order_id = order_text.strip().upper()

    if order_id not in book["orders"]:
        raise ValueError(f"Không có đơn {order_id}")

    order = book["orders"].pop(order_id)
    phone = order["phone"]

    book["by_phone"][phone].remove(order_id)

    if not book["by_phone"][phone]:
        del book["by_phone"][phone]

    return phone
