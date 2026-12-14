# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: Hoàng Mai Phương  Mã sinh viên: N25DTCN108

Quyết định: **giữ** (đúng ở mọi trường hợp, giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).
Bằng chứng: tên test `test_em_` em viết hoặc số đo thời gian em tự đo, kết quả với bản của AI và với bản em đã sửa.

| Hàm | Trường hợp em thử | Test hoặc số đo | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `note` | Ghi 2 dòng liên tiếp (kiểm tra thứ tự `list(room.log)`) và ghi thêm dòng khi nhật ký đã đầy (`log_size=3`) | `test_em_note_order`, `test_em_note_when_log_full` | Đỏ (FAILED): thứ tự bị ngược (`['SU_CO HV2002', 'SU_CO HV2001']`); khi đầy thì `appendleft` xóa mất dòng mới nhất bên phải (`'DEN HV2003'`) thay vì xóa dòng cũ nhất bên trái | **Sửa** | Dòng 10 dùng `room.log.appendleft(text)` trái quy ước `ExamRoom` (cũ ở trái, mới ở phải). Đổi thành `room.log.append(text)` | Xanh (PASSED): `list(room.log)` đúng thứ tự cũ → mới và tự xóa dòng cũ nhất khi đầy |
| `peek_next` | Hàng chờ `room.waiting` đang rỗng | `test_em_peek_next_empty` | Đỏ (FAILED): phát sinh `IndexError: deque index out of range` thay vì trả về `None` | **Sửa** | Dòng 15 truy cập thẳng `room.waiting[0]` không kiểm tra rỗng. Thêm `if not room.waiting: return None` trước khi trả `room.waiting[0]` | Xanh (PASSED): trả về `None` khi rỗng, trả đúng mã đầu hàng khi không rỗng |
| `move_all_to_backup` | Hàng chờ rất dài (`n = 25 000, 50 000, 100 000`) và hàng chờ rỗng | Đo bằng `timeit` trong `do_thoi_gian.py` (lặp 3 lần, lấy min) | Kết quả đúng nhưng chạy O(n²): `695.162 ms` → `2820.375 ms` (`4.06x`) → `11901.225 ms` (`4.22x`), đồng thời vi phạm quy định cấm dùng `list.pop(0)` | **Loại bỏ** | Dòng 23–26 sao chép sang `list` rồi lặp `queue.pop(0)` gây O(n²). Bỏ hoàn toàn vòng lặp `pop(0)`, viết lại O(n): `moved = list(room.waiting); room.waiting.clear(); return moved` | Xanh và đạt O(n): `0.297 ms` → `0.788 ms` (`2.65x`) → `1.436 ms` (`1.82x`), nhanh hơn ~8 300 lần ở `n = 100 000` |
| `waiting_position` | Hàng chờ rỗng, mã ở đầu/cuối hàng, mã không tồn tại, hàng chờ dài | `test_waiting_position` và kiểm tra biên hàng chờ rỗng (`waiting_position(ExamRoom(2), "HV2001") is None`) | Đúng ở mọi trường hợp (trả `None` khi rỗng hoặc không tìm thấy, không thay đổi `room.waiting`, duyệt `for` trên `deque` đạt O(n)) | **Giữ** | Không có lỗi; giữ nguyên mã nguồn | Xanh (PASSED) |

Bảng số đo `move_all_to_backup` (chép từ máy em; cách đo theo `do_thoi_gian.py` của lab Session 10):

| n | Bản AI (ms) | Tỉ lệ | Bản đã sửa (ms) | Tỉ lệ |
|---|---|---|---|---|
| 25 000 | 695.162 | — | 0.297 | — |
| 50 000 | 2820.375 | 4.06x | 0.788 | 2.65x |
| 100 000 | 11901.225 | 4.22x | 1.436 | 1.82x |

Kết quả cuối cùng của `python -m pytest -q test_ai_phong_thi.py`: `7 passed` (4 test có sẵn + 3 test `test_em_`).

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Trả lời trong 1-2 câu:

4 test của AI chỉ kiểm tra các ca bình thường với dữ liệu nhỏ và điều kiện kiểm tra quá lỏng: chỉ kiểm tra phần tử có mặt (`in room.log`) thay vì thứ tự và lúc nhật ký đầy ở `note`, bỏ qua trường hợp biên hàng chờ rỗng ở `peek_next`, và chỉ thử 3 thí sinh ở `move_all_to_backup` nên không phát hiện được độ phức tạp O(n²) của `list.pop(0)`.

Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi và chỗ em không đồng ý với câu trả lời:

- Câu lệnh: "Hãy rà soát bốn hàm trong `ai_phong_thi.py` theo quy ước lớp `ExamRoom` và kiểm tra các trường hợp biên (hàng chờ rỗng, nhật ký đầy, dữ liệu lớn)."
- Chỗ không đồng ý và bằng chứng: Không đồng ý với nhận định ban đầu của trợ lý AI trong docstring `ai_phong_thi.py` rằng dùng `room.log.appendleft(text)` giúp đọc nhật ký tiện hơn, vì `test_em_note_order` và `test_em_note_when_log_full` chứng minh cách đó đảo ngược thứ tự nhật ký và xóa nhầm dòng mới nhất khi `deque(maxlen=...)` đầy.
