# Nhật ký phản biện mã AI — IT-301 Session 10 (Phần C)

## 1. Bảng tổng hợp quyết định (Giữ – Sửa – Loại bỏ)

| Hàm | Quyết định | Lý do / Lỗi phát hiện | Bằng chứng kiểm chứng |
|---|---|---|---|
| `note(room, text)` | **Sửa** | Bản AI dùng `room.log.appendleft(text)` nên đẩy dòng mới sang đầu trái (phía cũ). Khi nhật ký đầy (`maxlen`), `deque` đẩy rơi mất dòng **mới nhất** ở bên phải thay vì dòng cũ nhất, làm đảo ngược quy ước cũ trái – mới phải. | `test_em_note_order_and_full_log` và `test_em_note_order_when_not_full` đều **đỏ** trước khi sửa (`list(room.log)` sai thứ tự), **xanh** sau khi đổi thành `room.log.append(text)`. |
| `peek_next(room)` | **Sửa** | Bản AI truy cập thẳng `room.waiting[0]` mà không kiểm tra hàng chờ rỗng, gây `IndexError: deque index out of range` thay vì trả về `None` như yêu cầu. Test của AI chỉ kiểm tra khi hàng chờ có sẵn phần tử nên không phát hiện. | `test_em_peek_next_empty_queue` **đỏ** (`IndexError`) trước khi sửa, **xanh** sau khi thêm kiểm tra `if not room.waiting: return None`. |
| `move_all_to_backup(room)` | **Sửa** | Bản AI chuyển `room.waiting` thành `list` rồi dùng vòng lặp `temp.pop(0)` để rút từng phần tử. Mỗi `list.pop(0)` tốn $O(n)$ do phải dịch toàn bộ phần tử còn lại sang trái -> tổng thời gian $O(n^2)$. Test nhỏ ($n=3$) vẫn xanh nhưng chậm nghiêm trọng khi hàng chờ dài. | `do_thoi_gian.py` đo với $n = 25\,000, 50\,000, 100\,000$: khi $n$ tăng 4 lần, bản AI chậm đi **20.21 lần** ($O(n^2)$). Sau khi đổi sang `room.waiting.popleft()` ($O(1)$ mỗi lần -> tổng $O(n)$), ở $n = 100\,000$ nhanh hơn **~130 lần**. |
| `waiting_position(room, code)` | **Giữ** | Duyệt `enumerate(room.waiting, start=1)` một lượt, đếm từ 1, trả `None` nếu không tìm thấy hoặc hàng rỗng, không làm biến đổi `room.waiting`, độ phức tạp $O(n)$ tối ưu cho `deque` không chỉ mục phụ. | Đạt cả `test_waiting_position_basic` và `test_em_waiting_position_empty_and_no_mutation`. |

## 2. Chi tiết kiểm thử trước và sau khi sửa (`pytest`)

- **Trước khi sửa** (`python -m pytest -q test_ai_phong_thi.py`):
  - 4 test gốc của AI (`test_note_basic`, `test_peek_next_basic`, `test_move_all_to_backup_basic`, `test_waiting_position_basic`): **4 passed**.
  - Các test phản biện mới thêm: **3 failed** (`test_em_note_order_and_full_log`, `test_em_note_order_when_not_full`, `test_em_peek_next_empty_queue`), 2 passed (`test_em_move_all_to_backup_empty_queue`, `test_em_waiting_position_empty_and_no_mutation`).
- **Sau khi sửa** (`python -m pytest -q test_phong_thi.py test_ai_phong_thi.py`):
  - Toàn bộ **17 passed** (8 test Phần A–B + 9 test Phần C).

## 3. Bảng đo thời gian `move_all_to_backup` (`do_thoi_gian.py`, `timeit.repeat`, `repeat=3`, lấy `min`)

| Kích thước hàng chờ $n$ | Trước khi sửa — `list.pop(0)` (giây) | Sau khi sửa — `deque.popleft()` (giây) | Tăng tốc |
|---:|---:|---:|---:|
| 25 000 | 0.043598 | 0.001304 | ~33.4x |
| 50 000 | 0.177774 | 0.003013 | ~59.0x |
| 100 000 | 0.881316 | 0.006791 | ~129.8x |

- **Tỉ lệ tăng thời gian khi $n$ tăng gấp 4 lần ($25\,000 \to 100\,000$):**
  - Trước khi sửa: `0.881316 / 0.043598 = 20.21x` (phù hợp hành vi bậc hai $O(n^2)$).
  - Sau khi sửa: `0.006791 / 0.001304 = 5.21x` (tuyến tính $O(n)$ cộng chi phí cấp phát bộ nhớ khi $n$ lớn).

## 4. Ghi nhận sử dụng AI ở Phần C (Mức AI-2)

- **Câu lệnh đã dùng để đối chiếu:** Yêu cầu liệt kê các bẫy phổ biến với `collections.deque(maxlen=...)`, hàng chờ rỗng và chi phí `list.pop(0)` khi phản biện bốn hàm `note`, `peek_next`, `move_all_to_backup`, `waiting_position`.
- **Điểm tự kiểm chứng và không đồng ý với gợi ý ban đầu của AI:**
  - Bộ test gốc của AI chỉ kiểm tra `text in room.log` thay vì so sánh thứ tự `list(room.log)` khi nhật ký đầy, nên che giấu lỗi `appendleft`. Em đã bổ sung assert trực tiếp trên toàn bộ danh sách `list(room.log)`.
  - Với `move_all_to_backup`, thay vì chỉ chép `list(room.waiting)` rồi `clear()` theo kiểu mẹo tắt, em dùng vòng lặp `room.waiting.popleft()` để vừa đạt $O(n)$ thực thụ đúng chuẩn hàng đợi `deque`, vừa kiểm chứng được độ lệch $O(n^2)$ so với $O(n)$ bằng số đo `timeit` thực tế ở `n = 25 000, 50 000, 100 000`.
