"""Quản lý phòng thi trực tuyến Rikkei Learn (IT-301 Session 10).

Phần A: Năm thao tác của phòng thi dùng collections.deque cho hàng chờ và nhật ký giới hạn.
Phần B: Bảng ANSWERS độ phức tạp Big-O thời gian.
"""
from collections import deque


class ExamRoom:
    """Phòng thi với hàng chờ (deque), danh sách đang thi (list) và nhật ký giới hạn."""

    def __init__(self, capacity, log_size=5):
        self.capacity = capacity
        self.waiting = deque()
        self.in_room = []
        self.log = deque(maxlen=log_size)


def arrive(room, code):
    """Đưa thí sinh code vào cuối hàng chờ và ghi 'DEN <code>'. Độ phức tạp: O(1)."""
    room.waiting.append(code)
    room.log.append(f"DEN {code}")


def admit(room):
    """Cho thí sinh từ đầu hàng chờ vào phòng tới khi đủ capacity hoặc hết hàng chờ.

    Trả về list mã thí sinh vừa vào theo đúng thứ tự; mỗi thí sinh ghi 'VAO <code>'.
    Mỗi thí sinh vào phòng tốn O(1).
    """
    admitted = []
    while len(room.in_room) < room.capacity and room.waiting:
        code = room.waiting.popleft()
        room.in_room.append(code)
        room.log.append(f"VAO {code}")
        admitted.append(code)
    return admitted


def rejoin(room, code):
    """Thí sinh đang thi bị rớt mạng: rời phòng, xếp lại đầu hàng chờ, ghi 'LAI <code>'.

    Trả về True nếu code đang thi; ngược lại trả về False và không thay đổi gì.
    """
    if code not in room.in_room:
        return False
    room.in_room.remove(code)
    room.waiting.appendleft(code)
    room.log.append(f"LAI {code}")
    return True


def finish(room, code):
    """Thí sinh đang thi nộp bài: rời phòng, ghi 'NOP <code>'.

    Trả về True nếu code đang thi; ngược lại trả về False và không thay đổi gì.
    """
    if code not in room.in_room:
        return False
    room.in_room.remove(code)
    room.log.append(f"NOP {code}")
    return True


def recent_log(room, k):
    """Trả về list tối đa k dòng nhật ký mới nhất (mới nhất đứng trước), không đổi room.log."""
    if k <= 0:
        return []
    result = []
    for entry in reversed(room.log):
        if len(result) == k:
            break
        result.append(entry)
    return result


# Phần B: Độ phức tạp thời gian theo n (số thí sinh trong hàng chờ)
ANSWERS = {
    "appendleft_deque": "O(1)",
    "insert_0_list": "O(n)",
    "drain_pop_0_list": "O(n^2)",
}


if __name__ == "__main__":
    room = ExamRoom(capacity=2, log_size=4)
    arrive(room, "HV2001")
    arrive(room, "HV2002")
    arrive(room, "HV2003")

    v1 = admit(room)
    print(f"vào phòng: {v1} | chờ: {list(room.waiting)}")

    r1 = rejoin(room, "HV2002")
    print(f"HV2002 rớt mạng: {r1} | chờ: {list(room.waiting)} | đang thi: {room.in_room}")

    v2 = admit(room)
    f1 = finish(room, "HV2001")
    f2 = finish(room, "HV9999")
    print(f"vào phòng: {v2} | nộp HV2001: {f1} | nộp HV9999: {f2}")

    r2 = rejoin(room, "HV2003")
    v3 = admit(room)
    print(f"HV2003 rớt mạng: {r2} | vào phòng: {v3} | đang thi: {room.in_room}")

    print(f"nhật ký mới nhất: {recent_log(room, 2)}")
    print(f"cả nhật ký: {recent_log(room, 10)}")
