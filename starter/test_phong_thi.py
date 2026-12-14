"""Bộ kiểm thử Phần A và Phần B cho phong_thi.py."""
from phong_thi import ExamRoom, arrive, admit, rejoin, finish, recent_log, ANSWERS


def test_arrive_and_order():
    room = ExamRoom(capacity=2, log_size=4)
    assert arrive(room, "HV2001") is None
    arrive(room, "HV2002")
    arrive(room, "HV2003")
    assert list(room.waiting) == ["HV2001", "HV2002", "HV2003"]
    assert room.in_room == []
    assert list(room.log) == ["DEN HV2001", "DEN HV2002", "DEN HV2003"]


def test_admit_respects_capacity_and_log_limit():
    room = ExamRoom(capacity=2, log_size=4)
    for code in ("HV2001", "HV2002", "HV2003"):
        arrive(room, code)
    entered = admit(room)
    assert entered == ["HV2001", "HV2002"]
    assert list(room.waiting) == ["HV2003"]
    assert room.in_room == ["HV2001", "HV2002"]
    assert list(room.log) == ["DEN HV2002", "DEN HV2003", "VAO HV2001", "VAO HV2002"]
    assert admit(room) == []


def test_rejoin_in_room_moves_to_front():
    room = ExamRoom(capacity=2, log_size=4)
    for code in ("HV2001", "HV2002", "HV2003"):
        arrive(room, code)
    admit(room)
    assert rejoin(room, "HV2002") is True
    assert list(room.waiting) == ["HV2002", "HV2003"]
    assert room.in_room == ["HV2001"]
    assert list(room.log) == ["DEN HV2003", "VAO HV2001", "VAO HV2002", "LAI HV2002"]


def test_rejoin_not_in_room_no_change():
    room = ExamRoom(capacity=2, log_size=4)
    arrive(room, "HV2001")
    arrive(room, "HV2002")
    admit(room)
    arrive(room, "HV2003")
    before_log = list(room.log)
    assert rejoin(room, "HV2003") is False
    assert rejoin(room, "HV9999") is False
    assert list(room.waiting) == ["HV2003"]
    assert room.in_room == ["HV2001", "HV2002"]
    assert list(room.log) == before_log


def test_finish_valid_and_invalid():
    room = ExamRoom(capacity=2, log_size=5)
    arrive(room, "HV2001")
    arrive(room, "HV2002")
    admit(room)
    assert finish(room, "HV2001") is True
    assert room.in_room == ["HV2002"]
    assert room.log[-1] == "NOP HV2001"
    before_log = list(room.log)
    assert finish(room, "HV9999") is False
    assert list(room.log) == before_log


def test_recent_log_does_not_mutate():
    room = ExamRoom(capacity=2, log_size=4)
    for code in ("HV2001", "HV2002", "HV2003"):
        arrive(room, code)
    admit(room)
    before = list(room.log)
    assert recent_log(room, 0) == []
    assert recent_log(room, 2) == ["VAO HV2002", "VAO HV2001"]
    assert recent_log(room, 10) == ["VAO HV2002", "VAO HV2001", "DEN HV2003", "DEN HV2002"]
    assert list(room.log) == before


def test_full_spec_scenario():
    room = ExamRoom(capacity=2, log_size=4)
    arrive(room, "HV2001")
    arrive(room, "HV2002")
    arrive(room, "HV2003")
    assert admit(room) == ["HV2001", "HV2002"]
    assert rejoin(room, "HV2002") is True
    assert admit(room) == ["HV2002"]
    assert finish(room, "HV2001") is True
    assert finish(room, "HV9999") is False
    assert rejoin(room, "HV2003") is False
    assert admit(room) == ["HV2003"]
    assert list(room.waiting) == []
    assert room.in_room == ["HV2002", "HV2003"]
    assert recent_log(room, 2) == ["VAO HV2003", "NOP HV2001"]
    assert recent_log(room, 10) == ["VAO HV2003", "NOP HV2001", "VAO HV2002", "LAI HV2002"]


def test_big_o_answers():
    assert ANSWERS["appendleft_deque"] == "O(1)"
    assert ANSWERS["insert_0_list"] == "O(n)"
    assert ANSWERS["drain_pop_0_list"] in ("O(n^2)", "O(n²)")
