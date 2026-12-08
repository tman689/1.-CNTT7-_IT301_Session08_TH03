"""Nghiệp vụ danh sách đặt cọc trước điện thoại mới của CellphoneS.

Danh sách là danh sách liên kết đơn có head (khách đặt sớm nhất), tail (khách cuối). Mỗi node giữ mã khách "KH" + 3 chữ số.
Vị trí người dùng nhập đếm từ 1; chỉ số trong lớp đếm từ 0. Không dùng list Python để lưu danh sách.
"""

PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng "A -> B -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        """Số node, đếm bằng cách duyệt từ head."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def add_last(self, value):
        """Thêm value vào cuối (sau tail)."""
        node = Node(value)
        if self.head is None:  # rỗng: node mới vừa là head vừa là tail
            self.head = node
        else:
            self.tail.next = node
        self.tail = node

    def get(self, index):
        """Giá trị của node thứ index (đếm từ 0); ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        current = self.head
        step = 0
        while current is not None and step < index:
            current = current.next
            step += 1
        if index < 0 or current is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        return current.value

    def insert_at(self, index, value):
        """Chèn value để nó đứng ở chỉ số index (0 là trước head, count() là sau tail); ngoài 0..count() báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:  # chèn trước head: O(1)
            self.head = Node(value, self.head)
            if self.tail is None:
                self.tail = self.head
            return
        previous = self.head  # đi đến node đứng trước vị trí chèn
        step = 0
        while previous is not None and step < index - 1:
            previous = previous.next
            step += 1
        if previous is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        previous.next = Node(value, previous.next)
        if previous is self.tail:  # chèn sau tail
            self.tail = previous.next

    def remove_at(self, index):
        """Xóa node ở chỉ số index, trả về giá trị; ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0 or self.head is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:  # xóa head: O(1)
            value = self.head.value
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return value
        previous = self.head
        step = 0
        while previous.next is not None and step < index - 1:
            previous = previous.next
            step += 1
        target = previous.next
        if target is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        previous.next = target.next
        if target is self.tail:  # xóa tail: lùi tail
            self.tail = previous
        return target.value


def make_list():
    """Có sẵn. Danh sách mẫu KH101 đến KH105."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    """Mã khách viết hoa, bỏ khoảng trắng; sai dạng báo ValueError("Mã khách phải có dạng KH và 3 chữ số"),
    đã có báo ValueError("Khách <mã> đã có trong danh sách")."""
    code = text.strip().upper()
    digits = code[2:]
    if not (len(code) == 5 and code.startswith("KH")
            and all(char in "0123456789" for char in digits)):
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")
    current = customers.head  # tìm mã trùng
    while current is not None:
        if current.value == code:
            raise ValueError(f"Khách {code} đã có trong danh sách")
        current = current.next
    return code


def parse_position(text, largest):
    """Vị trí (số nguyên 1..largest). Không phải số nguyên: ValueError("Vị trí phải là số nguyên");
    ngoài khoảng: ValueError("Vị trí phải từ 1 đến <largest>")."""
    try:
        position = int(text.strip())
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")
    if not 1 <= position <= largest:
        raise ValueError(f"Vị trí phải từ 1 đến {largest}")
    return position


def deposit(customers, text):
    """Khách đặt cọc: thêm vào cuối; trả về (mã, vị trí)."""
    code = check_code(customers, text)
    customers.add_last(code)
    return code, customers.count()


def prioritize(customers, text, position_text):
    """Chèn khách ưu tiên vào vị trí 1..count()+1; trả về (mã, vị trí). Kiểm tra mã trước, vị trí sau."""
    code = check_code(customers, text)  # mã trước
    position = parse_position(position_text, customers.count() + 1)  # vị trí sau
    customers.insert_at(position - 1, code)
    return code, position


def cancel_at(customers, position_text):
    """Hủy suất ở vị trí 1..count(); trả về (mã, vị trí). Danh sách rỗng báo ValueError("Danh sách đặt cọc đang trống")."""
    if customers.head is None:
        raise ValueError("Danh sách đặt cọc đang trống")
    position = parse_position(position_text, customers.count())
    return customers.remove_at(position - 1), position


def page(customers, start_text):
    """Tối đa PAGE_SIZE khách từ vị trí start (1..count()): list các cặp (vị trí, mã)."""
    start = parse_position(start_text, customers.count())
    current = customers.head
    for _ in range(start - 1):  # bỏ qua các node trước trang
        current = current.next
    result = []  # list chỉ để trả kết quả, không dùng để lưu danh sách
    position = start
    while current is not None and len(result) < PAGE_SIZE:
        result.append((position, current.value))
        current = current.next
        position += 1
    return result