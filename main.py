"""Chương trình menu dòng lệnh lịch sử ví ZaloPay."""

from vi_dien_tu import (
    make_txs,
    make_big_txs,
    money,
    balance,
    largest_spend,
    add_tx,
    benchmark,
    recursion_fails,
    RECURSION_SAFE
)

SIZES = (200, 400, 800)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ZALOPAY - LỊCH SỬ VÍ =====")
    print("1. Xem số dư và khoản chi lớn nhất")
    print("2. Nạp hoặc chi")
    print("3. Nạp lịch sử dài (giả lập)")
    print("4. Đo đệ quy và vòng lặp")
    print("5. Thoát")


def summary(txs):
    total, method = balance(txs)

    print(
        f"Số dư: {money(total)} "
        f"(tính bằng {method}, {len(txs)} giao dịch)"
    )

    # Chỉ tìm khoản chi bằng đệ quy khi lịch sử ngắn
    if len(txs) <= RECURSION_SAFE:
        spend = largest_spend(txs)

        if spend is None:
            print("Không có khoản chi.")
        else:
            print(
                f"Khoản chi lớn nhất: "
                f"{spend[0]} {money(spend[2])}"
            )


def benchmark_menu():
    print("n | đệ quy (ms) | vòng lặp (ms)")

    for n, rec_ms, loop_ms in benchmark(SIZES):
        print(f"{n} | {rec_ms:.3f} | {loop_ms:.3f}")

    if recursion_fails(5000):
        print("Đệ quy với 5000 giao dịch: gặp RecursionError")
    else:
        print("Đệ quy với 5000 giao dịch: không gặp RecursionError")


def main():
    txs = make_txs()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                summary(txs)

            elif choice == "2":
                kind = input("Loại (NAP/CHI): ")
                amount = input("Số tiền (đồng): ")

                tx = add_tx(txs, kind, amount)
                total, _ = balance(txs)

                print(
                    f"Đã ghi {tx[0]}. "
                    f"Số dư: {money(total)}"
                )

            elif choice == "3":
                txs.extend(make_big_txs(20000))

                print(
                    f"Đã nạp thêm 20000 giao dịch. "
                    f"Tổng: {len(txs)} giao dịch."
                )

            elif choice == "4":
                benchmark_menu()

            elif choice == "5":
                print("Tạm biệt!")
                break

            else:
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập số từ 1 đến 5."
                )

        except ValueError as error:
            print(f"Lỗi: {error}")

        except RecursionError:
            print("Lỗi: Vượt quá giới hạn đệ quy.")


if __name__ == "__main__":
    main()