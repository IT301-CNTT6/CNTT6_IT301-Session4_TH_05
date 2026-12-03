"""Nghiệp vụ lịch sử giao dịch ví ZaloPay của một người dùng."""
import timeit

RECURSION_SAFE = 500

SAMPLE_TXS = [
    ["ZP001", "NAP", 500000],
    ["ZP002", "CHI", 45000],
    ["ZP003", "CHI", 120000],
    ["ZP004", "NAP", 200000],
    ["ZP005", "CHI", 89000],
    ["ZP006", "CHI", 35000],
]


def make_txs():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return [t[:] for t in SAMPLE_TXS]


def make_big_txs(n):
    """Có sẵn. Lịch sử giả lập n giao dịch."""
    return [[f"ZP{k}", "NAP" if k % 3 == 0 else "CHI", 1000 + k % 9 * 1000] for k in range(n)]


def money(amount):
    """Có sẵn. 411000 -> "411.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def net_rec(txs, i=0):
    # Trường hợp cơ sở
    if i >= len(txs):
        return 0

    amount = txs[i][2]

    if txs[i][1] == "CHI":
        amount = -amount

    # Đệ quy theo chỉ số, không cắt list
    return amount + net_rec(txs, i + 1)


def net_loop(txs):
    total = 0

    for tx in txs:
        if tx[1] == "NAP":
            total += tx[2]
        else:
            total -= tx[2]

    return total


def balance(txs):
    # Chọn cách tính dựa vào số giao dịch
    if len(txs) <= RECURSION_SAFE:
        return net_rec(txs), "đệ quy"

    return net_loop(txs), "vòng lặp"


def largest_spend(txs, i=0):
    # Trường hợp cơ sở
    if i >= len(txs):
        return None

    current = txs[i]
    best = largest_spend(txs, i + 1)

    # Bỏ qua giao dịch nạp
    if current[1] != "CHI":
        return best

    # Dùng >= để bằng nhau lấy khoản đứng trước
    if best is None or current[2] >= best[2]:
        return current

    return best


def add_tx(txs, kind_text, amount_text):
    kind = kind_text.strip().upper()

    # Kiểm tra loại giao dịch
    if kind not in ("NAP", "CHI"):
        raise ValueError("Loại phải là NAP hoặc CHI")

    # Kiểm tra số tiền
    try:
        amount = int(amount_text)
    except (ValueError, TypeError):
        raise ValueError("Số tiền phải là số nguyên dương")

    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    # Kiểm tra số dư trước khi chi
    current_balance, _ = balance(txs)

    if kind == "CHI" and amount > current_balance:
        raise ValueError(
            f"Số dư không đủ: còn {money(current_balance)}"
        )

    # Tạo mã giao dịch tiếp theo
    code = f"ZP{len(txs) + 1:03d}"

    tx = [code, kind, amount]
    txs.append(tx)

    return tx


def benchmark(sizes, number=20):
    rows = []

    for n in sizes:
        txs = make_big_txs(n)

        # Đo thời gian trung bình một lần gọi
        rec_ms = timeit.timeit(
            lambda: net_rec(txs),
            number=number
        ) * 1000 / number

        loop_ms = timeit.timeit(
            lambda: net_loop(txs),
            number=number
        ) * 1000 / number

        rows.append((n, rec_ms, loop_ms))

    return rows


def recursion_fails(n):
    txs = make_big_txs(n)

    try:
        net_rec(txs)
        return False
    except RecursionError:
        return True