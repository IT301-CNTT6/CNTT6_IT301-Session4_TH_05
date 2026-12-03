# PHÂN TÍCH VÀ THIẾT KẾ: LỊCH SỬ VÍ ZALOPAY

## 1. Input / Output

| Chức năng | Đầu vào | Kết quả hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Xem số dư | Danh sách giao dịch | Số dư, phương pháp tính, số giao dịch | Lịch sử dài hơn 500 giao dịch thì dùng vòng lặp |
| Khoản chi lớn nhất | Danh sách giao dịch | Mã và số tiền chi lớn nhất | Không có khoản chi thì trả None; bằng nhau lấy khoản đứng trước |
| Nạp hoặc chi | Loại giao dịch, số tiền | Giao dịch mới, số dư mới | Sai loại, số tiền không hợp lệ, số dư không đủ |
| Nạp lịch sử dài | Lựa chọn 3 | Thêm 20.000 giao dịch giả lập | Không sử dụng đệ quy khi tính số dư |
| Đo hiệu năng | n = 200, 400, 800 | Bảng thời gian đệ quy và vòng lặp | Phát hiện RecursionError với 5.000 giao dịch |
| Thoát | Lựa chọn 5 | Tạm biệt! | Không có |

### Các bẫy dữ liệu

- Lịch sử dài 100.000 giao dịch: sử dụng net_loop().
- Lịch sử rỗng: số dư bằng 0.
- Không có khoản chi: largest_spend() trả None.
- Hai khoản chi bằng nhau: lấy khoản đứng trước.
- Sai loại: Lỗi: Loại phải là NAP hoặc CHI
- Sai số tiền: Lỗi: Số tiền phải là số nguyên dương
- Chi vượt số dư: Lỗi: Số dư không đủ: còn <tiền>
- Chi đúng bằng số dư: hợp lệ, số dư còn 0đ.
- Dữ liệu sai không làm thay đổi lịch sử.
- Menu sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.

## 2. Luồng chương trình

1. Khởi tạo lịch sử bằng make_txs().
2. Hiển thị menu chính.
3. Nhập lựa chọn từ 1 đến 5.
4. Nếu chọn 1:
   - Gọi balance() để tính số dư.
   - Nếu số giao dịch <= 500, sử dụng net_rec().
   - Nếu số giao dịch > 500, sử dụng net_loop().
   - Nếu lịch sử ngắn, gọi largest_spend().
5. Nếu chọn 2:
   - Nhập loại giao dịch và số tiền.
   - Kiểm tra dữ liệu.
   - Kiểm tra số dư nếu là giao dịch CHI.
   - Tạo mã và thêm giao dịch hợp lệ.
   - In số dư mới.
6. Nếu chọn 3:
   - Tạo 20.000 giao dịch giả lập.
   - Thêm vào cuối lịch sử.
7. Nếu chọn 4:
   - Đo thời gian bằng timeit.
   - In bảng kết quả.
   - Kiểm tra RecursionError với 5.000 giao dịch.
8. Nếu chọn 5:
   - Kết thúc chương trình.
9. Nếu dữ liệu hoặc lựa chọn sai:
   - In thông báo lỗi.
   - Quay lại menu chính.

## 3. Phân tích đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| net_rec(txs, i) | i >= len(txs), trả 0 | Cộng hoặc trừ số tiền hiện tại với net_rec(txs, i + 1) | i tăng 1 sau mỗi lần gọi |
| largest_spend(txs, i) | i >= len(txs), trả None | So sánh khoản chi hiện tại với kết quả đệ quy phía sau | i tăng 1 cho đến cuối list |

## 4. Call stack của net_rec

Ví dụ 3 giao dịch đầu tiên:

ZP001: NAP 500.000đ
ZP002: CHI 45.000đ
ZP003: CHI 120.000đ

### Giai đoạn gọi hàm

net_rec(txs, 0)
    500000 + net_rec(txs, 1)
        -45000 + net_rec(txs, 2)
            -120000 + net_rec(txs, 3)
                return 0

### Call stack tại thời điểm sâu nhất

+--------------------------+
| net_rec(txs, 3)          | <- Đỉnh stack
| return 0                 |
+--------------------------+
| net_rec(txs, 2)          |
| -120000 + kết quả sau    |
+--------------------------+
| net_rec(txs, 1)          |
| -45000 + kết quả sau     |
+--------------------------+
| net_rec(txs, 0)          |
| 500000 + kết quả sau     |
+--------------------------+

### Giai đoạn trả kết quả

net_rec(txs, 3) = 0
net_rec(txs, 2) = -120000 + 0 = -120000
net_rec(txs, 1) = -45000 - 120000 = -165000
net_rec(txs, 0) = 500000 - 165000 = 335000

Kết quả: 335.000đ.

Với n giao dịch, có n + 1 khung của net_rec
tồn tại đồng thời trên call stack.

- Thời gian: O(n).
- Bộ nhớ phụ: O(n).

## 5. Giới hạn đệ quy

Kiểm tra giới hạn bằng:

import sys
print(sys.getrecursionlimit())

Kết quả trên môi trường đo tham khảo: 1000.

Với 5.000 giao dịch, net_rec cần 5.001 khung
đệ quy, vượt giới hạn cho phép nên Python
phát sinh RecursionError.

Không nên tăng giới hạn đệ quy vì:

- Tốn thêm bộ nhớ cho call stack.
- Có thể gây tràn stack hoặc lỗi chương trình.
- Không giải quyết được vấn đề khi dữ liệu tiếp tục tăng.
- Vòng lặp có bộ nhớ phụ O(1), an toàn hơn.

Giải pháp: sử dụng RECURSION_SAFE = 500 để
tự động chuyển sang vòng lặp khi lịch sử dài.

## 6. Bảng số đo hiệu năng

Số đo tham khảo trên CPython 3.13.5,
mỗi thao tác được đo 20 lần bằng timeit.

| n | Đệ quy (ms) | Vòng lặp (ms) |
|---|---|---|
| 200 | 0.040 | 0.009 |
| 400 | 0.063 | 0.016 |
| 800 | 0.134 | 0.031 |

Đệ quy với 5.000 giao dịch: gặp RecursionError.

Với 100.000 giao dịch, vòng lặp mất khoảng
4,102 ms trong môi trường đo tham khảo.

### Nhận xét

- Khi n tăng gấp đôi, thời gian có xu hướng
  tăng khoảng gấp đôi.
- Cả hai phương pháp đều có thời gian O(n).
- Vòng lặp nhanh hơn do không phải tạo nhiều
  khung gọi hàm.
- Đệ quy sử dụng bộ nhớ phụ O(n).
- Vòng lặp sử dụng bộ nhớ phụ O(1).

## 7. So sánh đệ quy và vòng lặp

| Tiêu chí | Đệ quy | Vòng lặp |
|---|---|---|
| Thời gian | O(n) | O(n) |
| Bộ nhớ phụ | O(n) | O(1) |
| Tốc độ thực tế | Chậm hơn | Nhanh hơn |
| Lịch sử ngắn | Phù hợp | Phù hợp |
| Lịch sử dài | Có thể gặp RecursionError | An toàn hơn |

## 8. Độ phức tạp các hàm

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| net_rec | O(n) | O(n) |
| net_loop | O(n) | O(1) |
| balance khi n <= 500 | O(n) | O(n) |
| balance khi n > 500 | O(n) | O(1) |
| largest_spend | O(n) | O(n) |
| add_tx | O(n) | Phụ thuộc cách tính balance |

## 9. Kết luận

Đệ quy giúp biểu diễn bài toán rõ ràng nhưng
tốn bộ nhớ call stack và bị giới hạn độ sâu.

Vòng lặp phù hợp hơn với lịch sử giao dịch dài.

Chương trình kết hợp hai phương pháp để đảm
bảo tính đúng đắn, hiệu năng và độ an toàn.

Các hàm nghiệp vụ không gọi input() hoặc print().
