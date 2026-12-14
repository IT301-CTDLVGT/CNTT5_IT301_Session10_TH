"""Bốn hàm phụ trợ phòng thi (đã phản biện và sửa từ bản do AI viết)."""


def note(room, text):
    """Ghi một dòng sự cố vào phía mới (bên phải) của nhật ký; đầy thì bỏ dòng cũ nhất."""
    room.log.append(text)


def peek_next(room):
    """Xem thí sinh đứng đầu hàng chờ, hàng rỗng trả None, không đổi hàng chờ."""
    if not room.waiting:
        return None
    return room.waiting[0]


def move_all_to_backup(room):
    """Chuyển cả hàng chờ sang phòng dự bị bằng popleft() O(n), trả list mã theo thứ tự hàng."""
    moved = []
    while room.waiting:
        moved.append(room.waiting.popleft())
    return moved


def waiting_position(room, code):
    """Trả về vị trí trong hàng chờ (đếm từ 1); không có trả None."""
    for idx, item in enumerate(room.waiting, start=1):
        if item == code:
            return idx
    return None
