
# File: mau_in.py
"""Xử lý mẫu in hóa đơn Sapo bằng LinkedStack."""

# Bảng ánh xạ ngoặc đóng với ngoặc mở tương ứng.
PAIRS = {
    ")": "(",
    "]": "[",
    "}": "{"
}


class Node:
    """Node của danh sách liên kết đơn."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedStack:
    """Ngăn xếp cài bằng danh sách liên kết, đỉnh là head."""

    def __init__(self):
        self.head = None
        self._size = 0

    def push(self, value):
        """Thêm phần tử lên đỉnh Stack."""
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node
        self._size += 1

    def pop(self):
        """Lấy và xóa phần tử ở đỉnh Stack."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")

        value = self.head.value
        self.head = self.head.next
        self._size -= 1
        return value

    def peek(self):
        """Xem phần tử ở đỉnh Stack."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")

        return self.head.value

    def is_empty(self):
        """Kiểm tra Stack có rỗng không."""
        return self.head is None

    def size(self):
        """Trả về số phần tử trong Stack."""
        return self._size


def check_template(text):
    """Kiểm tra ngoặc và nháy kép trong mẫu in."""
    stack = LinkedStack()
    in_quotes = False
    quote_position = 0

    opening = "([{"
    closing = ")]}"

    for index, char in enumerate(text, start=1):

        # Xử lý dấu nháy kép.
        if char == '"':
            if not in_quotes:
                in_quotes = True
                quote_position = index
            else:
                in_quotes = False
            continue

        # Bỏ qua ký tự bên trong nháy kép.
        if in_quotes:
            continue

        # Gặp ngoặc mở thì lưu ký tự và vị trí.
        if char in opening:
            stack.push((char, index))

        # Gặp ngoặc đóng thì kiểm tra.
        elif char in closing:

            # Không có ngoặc mở.
            if stack.is_empty():
                return f"Vị trí {index}: dấu '{char}' không có dấu mở"

            open_char, open_position = stack.peek()

            # Ngoặc đóng không khớp.
            if PAIRS[char] != open_char:
                return (
                    f"Vị trí {index}: dấu '{char}' không khớp "
                    f"với '{open_char}' ở vị trí {open_position}"
                )

            # Ngoặc khớp thì lấy khỏi Stack.
            stack.pop()

    # Kiểm tra nháy kép chưa đóng.
    if in_quotes:
        return f"Vị trí {quote_position}: dấu nháy kép chưa được đóng"

    # Kiểm tra ngoặc mở chưa đóng.
    if not stack.is_empty():
        open_char, open_position = stack.peek()
        return f"Vị trí {open_position}: dấu '{open_char}' chưa được đóng"

    return None


def is_balanced(text):
    """Trả về True nếu mẫu in hợp lệ."""
    return check_template(text) is None


def clean(text):
    """Loại bỏ khoảng trắng hai đầu và kiểm tra độ dài."""
    text = text.strip()

    if not 1 <= len(text) <= 200:
        raise ValueError("Mẫu in phải có từ 1 đến 200 ký tự")

    return text


def add_template(templates, text):
    """Thêm mẫu in nếu nội dung hợp lệ."""
    text = clean(text)

    error = check_template(text)

    if error is not None:
        raise ValueError(error)

    templates.append(text)
    return text


def make_templates():
    """Danh sách các mẫu in đang sử dụng."""
    return [
        "Khách: {ten_khach} - Đơn [ma_don]",
        "Tổng tiền: (tong_tien) đồng",
        'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}'
    ]
