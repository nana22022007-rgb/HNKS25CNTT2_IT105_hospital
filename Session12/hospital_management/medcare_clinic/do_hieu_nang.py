"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân."""
    ket_qua = []
    for n in cac_n:
        # Dựng sẵn 3 cấu trúc dữ liệu có n phần tử (không tính vào thời gian đo)
        ds_list = list(range(n))

        q_linked = LinkedQueue()
        for i in range(n):
            q_linked.enqueue(i)

        q_deque = deque(range(n))

        def lay_het_list():
            while ds_list:
                ds_list.pop(0)

        def lay_het_linked():
            while not q_linked.is_empty():
                q_linked.dequeue()

        def lay_het_deque():
            while q_deque:
                q_deque.popleft()

        # Đo thời gian lấy hết từng cấu trúc bằng timeit (đổi sang ms, làm tròn 1 chữ số thập phân)
        ms_list = round(timeit.timeit(lay_het_list, number=1) * 1000, 1)
        ms_linked = round(timeit.timeit(lay_het_linked, number=1) * 1000, 1)
        ms_deque = round(timeit.timeit(lay_het_deque, number=1) * 1000, 1)
        ket_qua.append((n, ms_list, ms_linked, ms_deque))
    return ket_qua
