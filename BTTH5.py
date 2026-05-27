i = 1
total = 0
big_bill = 0
while True:
    price = int(input(f"Khách hàng {i} - Nhập giá trị hóa đơn: "))
    if price >= 1000000: big_bill += 1
    while True:
        ques = input("Có muốn nhập tiếp không? (C/K): ")
        if ques.upper() == "C" or ques.upper() == "K": break
    if ques.upper() == "C":
        i += 1
        total += price
    else:
        total += price
        break
print("--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print(f"Tổng số hóa đơn đã xử lý: {i} hóa đơn.")
print(f"Tổng doanh thu ngày hôm nay: {total} VND.")
print(f"Số hóa đơn lớn (≥ 1,000,000 VND): {big_bill} hóa đơn.")
print(f"Tỷ lệ hóa đơn lớn đạt: {(big_bill / i) * 100:.2f}% trên tổng số đơn hàng.")