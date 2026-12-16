# NHẬT KÝ DÙNG AI – MINI PROJECT MEDCARE CLINIC

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity (Gemini) | [Dán link chia sẻ cuộc trò chuyện] | Hoàn thiện Phần 2: `phong_kham.py` (FR-05–07), `vien_phi.py` (FR-08), `do_hieu_nang.py` (FR-09), `main.py` (FR-10), phản biện & sửa `ai_thong_ke.py` (FR-11), hỗ trợ tổng hợp báo cáo `PHAN_TICH.md` và `NHAT_KY_AI.md`. |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_vien_phi | Giữ | 1) `[{"ma_bn": "BN-1001", "vien_phi": 500000, "trang_thai": "da_kham"}, {"ma_bn": "BN-1002", "vien_phi": 950000, "trang_thai": "dang_kham"}]` → `1450000`.<br>2) `[]` → `0`. | Đúng hoàn toàn với yêu cầu, độ phức tạp O(n) tối ưu, mã gọn, không sửa dữ liệu đầu vào. |
| ai_bo_ho_so_da_kham | Sửa (viết bản mới `bo_ho_so_da_kham`) | `ds = [{"ma_bn": "BN-1001", "vien_phi": 500000, "trang_thai": "da_kham"}, {"ma_bn": "BN-1002", "vien_phi": 600000, "trang_thai": "da_kham"}, {"ma_bn": "BN-1003", "vien_phi": 700000, "trang_thai": "dang_kham"}]`.<br>- `ai_bo_ho_so_da_kham(ds)` trả sai `["BN-1002", "BN-1003"]` (bỏ sót `BN-1002`) và làm biến đổi trực tiếp `ds`.<br>- `bo_ho_so_da_kham(ds)` trả đúng `["BN-1003"]`, giữ nguyên `ds` ban đầu. | Vừa duyệt vừa gọi `ds_ho_so.remove(hs)` gây lỗi bỏ sót phần tử khi có hai hồ sơ `"da_kham"` liền kề, vi phạm yêu cầu không thay đổi `ds_ho_so` và có độ phức tạp O(n²). Bản sửa lọc sang list mới chạy đúng O(n), giữ nguyên thứ tự và không sửa đầu vào. |
| ai_dem_luot_kham | Giữ (trong phạm vi C-03, cần lưu ý hiệu năng; loại bỏ/thay bằng `dict` khi triển khai thực tế dữ liệu lớn) | 1) Đúng logic: `["BN-1001", "BN-2002", "BN-1001", "CC-0001", "BN-2002"]` → `[("BN-1001", 2), ("BN-2002", 2), ("CC-0001", 1)]`; `[]` → `[]`.<br>2) Đo hiệu năng với `n` mã khác nhau: `n=1000` mất `96.3 ms`, `n=2000` mất `481.7 ms`, `n=4000` mất `1587.6 ms`. | Trả kết quả đúng yêu cầu và không dùng `dict`/`set` (phù hợp ràng buộc C-03), nhưng mỗi lượt lặp vừa tạo list tạm `[cap[0] for cap in ket_qua]` vừa gọi `ds_ma_bn.count(ma)` nên độ phức tạp là O(n²), tăng ~4 lần mỗi khi `n` gấp đôi. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Trong quá trình hoàn thiện và tự kiểm thử Phần 2, đã kiểm chứng bằng các trường hợp biên và phát hiện/chủ động chặn các lỗi dễ gặp sau:

1. **Chặn lỗi kiểu `bool` khi kiểm tra mức độ khẩn cấp trong `PhongKham.tiep_nhan` (`phong_kham.py`):**
   - Trong Python, `bool` là lớp con của `int` (`isinstance(True, int)` là `True` và `int(True) == 1`), nên nếu chỉ kiểm tra `isinstance(muc_do_text, int)` thì đầu vào `True` sẽ bị nhận nhầm là mức độ `1` thay vì báo lỗi.
   - **Dữ liệu thử làm lộ lỗi:** `pk.tiep_nhan("BN-9999", True)` và `pk.tiep_nhan("BN-9999", False)`, cùng các chuỗi biên `"0"`, `"11"`, `"-1"`, `"3.5"`, `""`, `"abc"`.
   - **Cách xử lý:** Kiểm tra `isinstance(muc_do_text, bool)` trước khi ép kiểu `int` và kiểm tra khoảng `1 <= muc_do <= 10`, đảm bảo đều báo đúng `ValueError("Mức độ khẩn cấp phải là số nguyên từ 1 đến 10")`.

2. **Kiểm chứng trường hợp biên cho các chức năng Phần 2 khác:**
   - **Luân phiên gọi khám (`FR-06`):** Thử kịch bản 5 ca ưu tiên (`UU-0001`..`UU-0005`) và 2 ca thường (`TH-0001`, `TH-0002`), xác nhận thứ tự gọi chính xác là `UU-0001, UU-0002, UU-0003, TH-0001, UU-0004, UU-0005, TH-0002, None` và `gan_day` chỉ giữ đúng 5 bệnh nhân gần nhất theo thứ tự cũ trước (`UU-0003` đến `TH-0002`).
   - **Đệ quy viện phí (`FR-08`):** Thử với `so_ngay = 0, 1, 3, 4, 10, 12` và các bảng giá tuỳ chỉnh 1 bậc `[(None, 300000)]` hoặc nhiều bậc `[(2, 100), (2, 200), (None, 300)]`, đảm bảo không dùng vòng lặp hay hàm gộp.
   - **Giao diện menu (`FR-10`):** Chạy kịch bản nhập sai liên tục (mã bệnh nhân sai định dạng, mức độ âm/chữ/vượt 10, rời hàng người không tồn tại, số ngày `0`/`91`/`abc`, lựa chọn menu `99`), xác nhận chương trình không bao giờ văng `Traceback` và in đúng định dạng dòng `Lịch khám: ...` (ẩn khi báo `"Lỗi: Mã bệnh nhân không hợp lệ"` hoặc `"Lỗi: Bệnh nhân đã có lịch khám"` ở mục 5–6).
