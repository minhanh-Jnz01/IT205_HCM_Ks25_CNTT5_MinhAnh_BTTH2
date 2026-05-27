sum = 0
total_revenue  = 0
Revenue_met_expectations = 0
for i in range(1, 8, 1):
    total_revenue = int(input(f"Nhập doanh thu ngày {i}: "))
    if total_revenue >= 5000000:
        Revenue_met_expectations += 1
    sum += total_revenue


avg = float(sum /7)

print("-----BÁO CÁO DOANH THU TUẦN RIKKEI STORE-----")
print(f"Tổng doanh thu cả tuần: {sum}")
print(f"Doanh thu trung bình mỗi ngày:  {avg:.2f}")
print(f"Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND): {Revenue_met_expectations} ngày")