"""Kiểm thử cho ai_phong_thi.py: 4 test gốc của AI + các test phản biện (test_em_*)."""
from phong_thi import ExamRoom
from ai_phong_thi import note, peek_next, move_all_to_backup, waiting_position


# --- 4 test gốc do AI viết ---

def test_note_basic():
    room = ExamRoom(capacity=2, log_size=5)
    note(room, "SUCO mat_mang")
    assert "SUCO mat_mang" in room.log


def test_peek_next_basic():
    room = ExamRoom(capacity=2)
    room.waiting.extend(["HV2001", "HV2002"])
    assert peek_next(room) == "HV2001"
    assert list(room.waiting) == ["HV2001", "HV2002"]


def test_move_all_to_backup_basic():
    room = ExamRoom(capacity=2)
    room.waiting.extend(["HV2001", "HV2002", "HV2003"])
    moved = move_all_to_backup(room)
    assert moved == ["HV2001", "HV2002", "HV2003"]
    assert len(room.waiting) == 0


def test_waiting_position_basic():
    room = ExamRoom(capacity=2)
    room.waiting.extend(["HV2001", "HV2002", "HV2003"])
    assert waiting_position(room, "HV2002") == 2
    assert waiting_position(room, "HV9999") is None


# --- Các test phản biện của em (test_em_*) ---

def test_em_note_order_and_full_log():
    """Nhật ký phải ghi dòng mới sang phải; khi đầy chỉ bỏ dòng cũ nhất bên trái."""
    room = ExamRoom(capacity=2, log_size=3)
    room.log.extend(["DEN HV2001", "DEN HV2002", "VAO HV2001"])
    note(room, "SUCO rot_mang")
    assert list(room.log) == ["DEN HV2002", "VAO HV2001", "SUCO rot_mang"]


def test_em_note_order_when_not_full():
    """Dòng ghi bằng note phải đứng sau các dòng đã ghi trước đó (cũ trái, mới phải)."""
    room = ExamRoom(capacity=2, log_size=5)
    room.log.append("DEN HV2001")
    note(room, "SUCO canh_bao")
    assert list(room.log) == ["DEN HV2001", "SUCO canh_bao"]


def test_em_peek_next_empty_queue():
    """Hàng chờ rỗng thì peek_next phải trả None, không văng IndexError."""
    room = ExamRoom(capacity=2)
    assert peek_next(room) is None
    assert list(room.waiting) == []


def test_em_move_all_to_backup_empty_queue():
    """Hàng chờ rỗng thì move_all_to_backup trả về list rỗng."""
    room = ExamRoom(capacity=2)
    assert move_all_to_backup(room) == []
    assert list(room.waiting) == []


def test_em_waiting_position_empty_and_no_mutation():
    """Hàng chờ rỗng trả None và không làm biến đổi hàng chờ."""
    room = ExamRoom(capacity=2)
    assert waiting_position(room, "HV2001") is None
    room.waiting.extend(["HV2001", "HV2002"])
    assert waiting_position(room, "HV2001") == 1
    assert list(room.waiting) == ["HV2001", "HV2002"]
