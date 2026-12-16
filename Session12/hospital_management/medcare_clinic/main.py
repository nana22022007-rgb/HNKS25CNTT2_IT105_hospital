"""Phần 2 (AI-1): chương trình menu MedCare Clinic. Chạy: python main.py"""
from phong_kham import PhongKham, chuan_hoa_ma_bn
from lich_kham import LichKham
from vien_phi import vien_phi, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== MEDCARE - QUẢN LÝ PHÒNG KHÁM =====
1. Tiếp nhận bệnh nhân
2. Gọi bệnh nhân vào khám
3. Bệnh nhân rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch khám
6. Huỷ lịch khám
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính viện phí nội trú
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list mã bệnh nhân thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    pk = PhongKham()
    lich = LichKham()
    print(MENU)

    while True:
        try:
            chon = input("Chọn chức năng (0-10): ").strip()
        except EOFError:
            break

        try:
            if chon == "1":
                ma_bn_text = input("Mã bệnh nhân: ")
                muc_do_text = input("Mức độ khẩn cấp (1-10): ")
                hang, ma_bn = pk.tiep_nhan(ma_bn_text, muc_do_text)
                if hang == "uu_tien":
                    print(f"Đã xếp {ma_bn} vào hàng ưu tiên.")
                else:
                    print(f"Đã xếp {ma_bn} vào hàng thường.")

            elif chon == "2":
                ma_bn = pk.goi_kham()
                if ma_bn is not None:
                    print(f"Mời bệnh nhân {ma_bn} vào phòng khám.")
                else:
                    print("Không có bệnh nhân đang chờ.")

            elif chon == "3":
                ma_bn_text = input("Mã bệnh nhân: ")
                ma_bn = chuan_hoa_ma_bn(ma_bn_text)
                if pk.roi_hang(ma_bn):
                    print(f"Bệnh nhân {ma_bn} đã rời hàng chờ.")
                else:
                    print("Lỗi: Không tìm thấy bệnh nhân trong hàng chờ")

            elif chon == "4":
                so_uu_tien, so_thuong = pk.so_cho()
                print(f"Ưu tiên ({so_uu_tien}): {noi(pk.hang_uu_tien.to_list())}")
                print(f"Thường ({so_thuong}): {noi(pk.hang_thuong.to_list())}")
                print(f"Vừa gọi: {noi(list(pk.gan_day))}")

            elif chon == "5":
                ma_bn_text = input("Mã bệnh nhân: ")
                ma_bn = chuan_hoa_ma_bn(ma_bn_text)
                lich.dat_lich(ma_bn)
                print(f"Đã đặt lịch cho {ma_bn}.")
                print(f"Lịch khám: {noi(lich.ds_lich)}")

            elif chon == "6":
                ma_bn_text = input("Mã bệnh nhân: ")
                ma_bn = chuan_hoa_ma_bn(ma_bn_text)
                if lich.huy_lich(ma_bn):
                    print(f"Đã huỷ lịch của {ma_bn}.")
                else:
                    print("Lỗi: Không có lịch của bệnh nhân này")
                print(f"Lịch khám: {noi(lich.ds_lich)}")

            elif chon == "7":
                ma_bn = lich.hoan_tac()
                if ma_bn is not None:
                    print(f"Đã hoàn tác thao tác của {ma_bn}.")
                else:
                    print("Không có thao tác để hoàn tác.")
                print(f"Lịch khám: {noi(lich.ds_lich)}")

            elif chon == "8":
                ma_bn = lich.lam_lai()
                if ma_bn is not None:
                    print(f"Đã làm lại thao tác của {ma_bn}.")
                else:
                    print("Không có thao tác để làm lại.")
                print(f"Lịch khám: {noi(lich.ds_lich)}")

            elif chon == "9":
                so_ngay_text = input("Số ngày nằm viện: ").strip()
                try:
                    so_ngay = int(so_ngay_text)
                except ValueError:
                    raise ValueError("Số ngày phải là số nguyên từ 1 đến 90")
                if so_ngay < 1 or so_ngay > 90:
                    raise ValueError("Số ngày phải là số nguyên từ 1 đến 90")
                tien = vien_phi(so_ngay)
                print(f"Viện phí {so_ngay} ngày: {dinh_dang_tien(tien)}")

            elif chon == "10":
                ket_qua = do_goi_het([20000, 40000, 80000])
                print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for n, ms_list, ms_linked, ms_deque in ket_qua:
                    print(f"{n} | {ms_list} | {ms_linked} | {ms_deque}")

            elif chon == "0":
                print("Tạm biệt!")
                print()
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")

        except ValueError as e:
            print(f"Lỗi: {e}")
        except Exception as e:
            print(f"Lỗi: {e}")

        print()


if __name__ == "__main__":
    main()
