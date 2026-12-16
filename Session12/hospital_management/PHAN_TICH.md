# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT MEDCARE CLINIC

- **Họ tên:** [Điền họ tên sinh viên]
- **Lớp:** [Điền lớp]
- **Link repository:** [Điền link GitHub repository]
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel64 Family 6 Model 186 Stepping 2 (GenuineIntel), Windows 11 (10.0.26300), Python 3.14.6

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng bệnh nhân chờ (FR-01, FR-05) | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`, `_size`) | `enqueue`: O(1); `dequeue`: O(1); `size`: O(1); kiểm tra trùng khi `tiep_nhan`: O(n) | Đảm bảo nguyên tắc FIFO với thêm cuối và lấy đầu đều O(1), tuân thủ ràng buộc C-02 (tự cài bằng `Node`, không dùng `list`/`deque`). | `list` với `pop(0)` bị loại vì `pop(0)` phải dịch toàn bộ phần tử còn lại sang trái nên tốn O(n) mỗi lần gọi khám. |
| Gọi khám luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) kết hợp biến đếm nguyên `_lien_tiep` | `goi_kham`: O(1); `so_cho`: O(1) | Tách riêng 2 nhóm mức độ giúp lấy đúng người đứng đầu mỗi hàng trong O(1) và dễ kiểm soát chống bỏ đói hàng thường sau 3 lượt ưu tiên liên tiếp. | Một hàng đợi ưu tiên (`heapq` / priority queue) bị loại vì các ca ưu tiên cao có thể làm bệnh nhân thường chờ vô hạn và mỗi thao tác thêm/lấy tốn O(log n). |
| Bệnh nhân rời hàng chờ (FR-07) | Duyệt tuyến tính và ngắt liên kết `Node` trên `LinkedQueue` (`roi_hang`) | `roi_hang`: O(n) | Tìm node theo mã bệnh nhân rồi cập nhật lại con trỏ `prev.next`, `head`, `tail` tại chỗ mà không phải dịch chuyển các phần tử khác, tuân thủ C-03. | Dùng `dict` ánh xạ mã bệnh nhân sang `Node` bị loại vì vi phạm ràng buộc C-03 (không dùng `dict`, `set` tra cứu nhanh). |
| Lịch khám có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) + hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `dat_lich`: O(n) (kiểm tra trùng); `huy_lich`: O(n); `push`/`pop`/`clear` trên stack: O(1) | Ngăn xếp LIFO khớp tự nhiên với cơ chế Hoàn tác/Làm lại (thao tác gần nhất hoàn tác trước); `ds_lich` lưu thứ tự lượt khám và hỗ trợ chèn lại đúng `vi_tri` khi hoàn tác thao tác huỷ. | Lưu bản sao toàn bộ `ds_lich` sau mỗi thao tác bị loại vì tốn bộ nhớ O(n) cho mỗi lần thao tác (tổng O(m·n)). |
| Danh sách 5 bệnh nhân vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append`: O(1); chuyển sang list để hiển thị: O(1) (tối đa 5 phần tử) | Tự động đẩy phần tử cũ nhất ra khi vượt quá 5 phần tử với chi phí O(1), luôn giữ đúng thứ tự cũ trước – mới sau. | `list` kèm `pop(0)` hoặc cắt lát `[-5:]` bị loại vì dài dòng hơn và phát sinh thao tác dịch chuyển hoặc tạo list mới mỗi lần gọi khám. |
| Tính viện phí theo bậc (FR-08) | Danh sách các bộ bậc giá `[(so_ngay_bac, don_gia), ...]` xử lý bằng đệ quy | `vien_phi`: O(k) thời gian và O(k) bộ nhớ ngăn xếp gọi hàm (với `k` là số bậc giá) | Đáp ứng đúng yêu cầu bắt buộc FR-08 (dùng đệ quy, không dùng vòng lặp/comprehension/`sum`/`map`/`reduce`), tổng quát với mọi bảng giá có bậc cuối `None`. | Dùng vòng lặp `for`/`while` bị loại vì bị cấm trực tiếp bởi FR-08; công thức `if/elif` cố định 3 bậc bị loại vì không tổng quát khi đổi `bang_gia`. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Chỉ tạo một `Node` mới và gắn trực tiếp vào sau con trỏ `tail` rồi cập nhật `tail` và `_size`. |
| LinkedQueue.dequeue | O(1) | Chỉ lấy giá trị tại `head`, dời `head` sang `head.next` và giảm `_size` mà không cần duyệt hàng. |
| LinkedQueue.roi_hang | O(n) | Trường hợp xấu nhất (phần tử ở cuối hàng hoặc không tồn tại) phải duyệt toàn bộ `n` node từ `head` đến `tail`. |
| LichKham.huy_lich | O(n) | Phải tìm vị trí `ma_bn` trong `ds_lich` và gọi `pop(vi_tri)` dịch các phần tử phía sau sang trái, đều tốn O(n). |
| LichKham.hoan_tac (thao tác huỷ) | O(n) | Dù `pop`/`push` trên `LinkedStack` là O(1), bước `ds_lich.insert(vi_tri, ma_bn)` phải dịch tối đa `n` phần tử sang phải khi chèn về đầu danh sách. |
| PhongKham.tiep_nhan | O(n) | Phải duyệt kiểm tra trùng `ma_bn` trong cả hai hàng chờ (không dùng `dict`/`set` theo C-03), trong khi bước `enqueue` cuối là O(1). |
| PhongKham.goi_kham | O(1) | Chỉ kiểm tra trạng thái rỗng, so sánh biến đếm `_lien_tiep`, gọi `dequeue()` O(1) và thêm vào `deque(maxlen=5)` O(1). |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 355.3 | 5.1 | 1.3
40000 | 1484.2 | 4.5 | 1.2
80000 | 5899.4 | 8.6 | 2.3
```

Khi `n` gấp đôi, thời gian của `list.pop(0)` tăng xấp xỉ **4 lần** (từ 355.3 ms lên 1484.2 ms ≈ 4,18 lần; từ 1484.2 ms lên 5899.4 ms ≈ 3,97 lần) vì mỗi lần `pop(0)` tốn O(n) để dời phần tử nên gọi hết `n` phần tử có độ phức tạp O(n²). Ngược lại, `LinkedQueue` và `deque` đều có mỗi thao tác lấy đầu là O(1) nên tổng thời gian lấy hết `n` phần tử tăng tuyến tính O(n) — cụ thể từ `n = 40000` lên `n = 80000`, `LinkedQueue` tăng khoảng 1,91 lần (4.5 ms → 8.6 ms) và `deque` tăng khoảng 1,92 lần (1.2 ms → 2.3 ms), còn mốc `n = 20000` hơi cao nhẹ do dao động warm-up/tần số CPU. `deque` nhanh hơn `LinkedQueue` khoảng 3,7 lần nhờ được cài đặt bằng C với các khối mảng liên tiếp, giảm chi phí cấp phát đối tượng Python. Kết luận: tuyệt đối không dùng `list.pop(0)` làm hàng đợi cho MedCare Clinic; trong yêu cầu tự cài đặt của đồ án (C-02) ta dùng `LinkedQueue` để đạt O(1), còn khi triển khai thực tế trong Python nên dùng `collections.deque`.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_vien_phi | Đúng | O(n) | Duyệt qua đúng một lượt toàn bộ `ds_ho_so` và cộng dồn `hs["vien_phi"]`, xử lý đúng cả trường hợp danh sách rỗng (trả `0`), không làm thay đổi dữ liệu đầu vào. |
| ai_bo_ho_so_da_kham | Sai | O(n²) | Vi phạm hai yêu cầu: (1) dùng `ds_ho_so.remove(hs)` làm thay đổi trực tiếp list đầu vào; (2) vừa duyệt `for` vừa xoá trên chính list đang duyệt làm dịch chỉ số và bỏ sót hồ sơ `"da_kham"` đứng ngay sau một hồ sơ `"da_kham"` vừa bị xoá. Ngoài ra mỗi lệnh `remove()` tốn O(n) nên tổng thời gian xấu nhất là O(n²). |
| ai_dem_luot_kham | Đúng kết quả, nhưng hiệu năng kém | O(n²) | Trả đúng danh sách `(ma_bn, so_luot)` theo thứ tự xuất hiện đầu tiên và không dùng `dict`/`set` (phù hợp C-03), nhưng ở mỗi phần tử lại tạo list tạm `[cap[0] for cap in ket_qua]` để kiểm tra `not in` (O(k)) và gọi `ds_ma_bn.count(ma)` (O(n)), khiến độ phức tạp lên tới O(n²) và rất chậm khi `n` lớn. |
