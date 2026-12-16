from ctdl import LinkedQueue, LinkedStack
from lich_kham import LichKham


# 1. Kiểm tra Hàng đợi lúc rỗng và khi chỉ có 1 phần tử
def test_hang_doi_rong_va_mot_phan_tu():
    q = LinkedQueue()

    # Lúc mới tạo: rỗng, gọi dequeue() phải báo lỗi
    try:
        q.dequeue()
        assert False
    except IndexError as e:
        assert str(e) == "hàng đợi rỗng"

    # Thêm 1 phần tử rồi lấy ra hết -> head và tail phải về None
    q.enqueue("BN-01")
    assert q.dequeue() == "BN-01"
    assert q.is_empty() is True
    assert q.head is None
    assert q.tail is None

    # Lấy hết rồi thêm lại vẫn phải chạy bình thường
    q.enqueue("BN-02")
    assert q.peek() == "BN-02"


# 2. Kiểm tra bệnh nhân rời hàng đợi (đầu, giữa, cuối, duy nhất)
def test_hang_doi_roi_hang():
    q = LinkedQueue()
    assert q.roi_hang("BN-99") is False  # Rời hàng khi rỗng

    q.enqueue("BN-01")
    q.enqueue("BN-02")
    q.enqueue("BN-03")
    q.enqueue("BN-04")

    # Rời ở giữa (BN-02)
    assert q.roi_hang("BN-02") is True
    assert q.to_list() == ["BN-01", "BN-03", "BN-04"]

    # Rời ở đầu (BN-01)
    assert q.roi_hang("BN-01") is True
    assert q.to_list() == ["BN-03", "BN-04"]

    # Rời ở cuối (BN-04) -> tail phải cập nhật về BN-03
    assert q.roi_hang("BN-04") is True
    assert q.tail.value == "BN-03"

    # Rời phần tử duy nhất còn lại (BN-03) -> head và tail về None
    assert q.roi_hang("BN-03") is True
    assert q.head is None
    assert q.tail is None


# 3. Kiểm tra Ngăn xếp (rỗng, thêm/lấy, xóa sạch)
def test_ngan_xep():
    s = LinkedStack()

    # Lúc rỗng gọi pop() phải báo lỗi
    try:
        s.pop()
        assert False
    except IndexError as e:
        assert str(e) == "ngăn xếp rỗng"

    s.push("A")
    s.push("B")
    assert s.peek() == "B"
    assert s.pop() == "B"
    assert s.size() == 1

    # Xóa sạch ngăn xếp
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0


# 4. Kiểm tra Đặt lịch trùng và Hủy lịch
def test_lich_kham_dat_va_huy():
    lk = LichKham()
    lk.dat_lich("BN-01")

    # Đặt trùng mã BN-01 phải báo lỗi ValueError
    try:
        lk.dat_lich("BN-01")
        assert False
    except ValueError as e:
        assert str(e) == "Bệnh nhân đã có lịch khám"

    # Hủy người không có trong lịch -> False
    assert lk.huy_lich("BN-99") is False

    # Hủy người có trong lịch -> True
    assert lk.huy_lich("BN-01") is True
    assert lk.ds_lich == []


# 5. Kiểm tra Hoàn tác (Undo) trả bệnh nhân về đúng vị trí cũ
def test_lich_kham_hoan_tac():
    lk = LichKham()
    assert lk.hoan_tac() is None  # Chưa làm gì thì hoàn tác trả None

    lk.dat_lich("BN-01")
    lk.dat_lich("BN-02")
    lk.dat_lich("BN-03")

    # Hủy người ở giữa (BN-02), sau đó hoàn tác -> BN-02 phải về lại giữa
    lk.huy_lich("BN-02")
    assert lk.ds_lich == ["BN-01", "BN-03"]

    assert lk.hoan_tac() == "BN-02"
    assert lk.ds_lich == ["BN-01", "BN-02", "BN-03"]


# 6. Kiểm tra Làm lại (Redo) và mất Làm lại khi có thao tác mới
def test_lich_kham_lam_lai():
    lk = LichKham()
    assert lk.lam_lai() is None  # Chưa hoàn tác thì làm lại trả None

    lk.dat_lich("BN-01")
    lk.dat_lich("BN-02")

    # Hoàn tác BN-02 rồi Làm lại BN-02
    assert lk.hoan_tac() == "BN-02"
    assert lk.lam_lai() == "BN-02"
    assert lk.ds_lich == ["BN-01", "BN-02"]

    # Hoàn tác BN-02, nhưng sau đó lại đặt lịch mới (BN-03) -> mất quyền làm lại BN-02
    assert lk.hoan_tac() == "BN-02"
    lk.dat_lich("BN-03")
    assert lk.lam_lai() is None