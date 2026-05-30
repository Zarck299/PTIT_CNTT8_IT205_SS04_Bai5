# Quy tắc 1 (Luồng nhập linh hoạt): Chương trình cho phép nhập giá trị hóa đơn (số nguyên) 
# của từng khách hàng một cách liên tục. Sau khi xử lý xong một hóa đơn, hệ thống phải hỏi
# thu ngân xem có muốn tiếp tục nhập hóa đơn tiếp theo hay muốn dừng lại để xuất báo cáo. 
# Quy trình này lặp đi lặp lại cho đến khi thu ngân chủ động chọn dừng (bằng cách gõ ký tự K hoặc k).
# Quy tắc 2 (Xử lý dữ liệu thời gian thực): Ngay trong quá trình thu ngân đang nhập dữ liệu, hệ 
# thống phải tự động tính toán đồng thời: cộng dồn tổng số tiền doanh thu, đếm tổng số lượng hóa
#  đơn đã phục vụ, và ghi nhận riêng số lượng các "hóa đơn lớn" (hóa đơn có giá trị từ 1,000,000 VND trở lên).
# Quy tắc 3 (Báo cáo tổng kết toàn diện): Khi thu ngân chọn dừng nhập, hệ thống ngay lập tức in 
# ra báo cáo gồm: Tổng doanh thu, Tổng số hóa đơn, và Tỷ lệ phần trăm (%) của nhóm hóa đơn lớn 
# trên tổng số hóa đơn đã bán.
# Quy tắc 4 (An toàn hệ thống): Thiết kế chương trình thông minh, đảm bảo nếu quản lý vừa mở 
# phần mềm lên đã chọn dừng lại ngay (khi chưa có hóa đơn nào được nhập), hệ thống vẫn hoạt động 
# an toàn, không bị sập hay phát sinh lỗi tính toán toán học.

#Input: Nhập giá trị hóa đơn từng khách
#Output: Tổng số hóa đơn đã xử lí, tổng doanh thu hôm nay, 
#số hóa đơn lớn hơn 1000000, tỉ lệ hóa đơn lớn
total_revenue = 0
big_bill = 0
total_bill = 0
percent_big_bill = 0
choice = input("Nhập C để bắt đầu hoặc K để kết thúc: ")
while choice != "K" and choice != "k":
    bill = int(input(f"Khách hàng {total_bill + 1} - Nhập giá trị hóa đơn: "))
    total_revenue += bill
    total_bill = total_bill + 1
    if bill >= 1000000:
        big_bill += 1
    choice = input("Có muốn nhập tiếp không? (C/K): ")
if total_bill > 0:
    percent_big_bill = (big_bill / total_bill) * 100
else:
    percent_big_bill = 0
print("--- Báo cáo doanh thu cuối ngày RIKKEI STORE ---\n")
print(f"Tổng số hóa đơn đã xử lí trong ngày: {total_bill} hóa đơn\n")
print(f"Tổng doanh thu ngày hôm nay: {total_revenue} VNĐ\n")
print(f"Số hóa đơn lớn(>= 1000000): {big_bill} hóa đơn\n")
print(f"Tỉ lệ hóa đơn lớn đạt: {percent_big_bill:.2f}% trên tổng số đơn hàng")