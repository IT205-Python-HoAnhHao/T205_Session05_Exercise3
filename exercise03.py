#input:
# num_rooms: số lượng phòng học cần kiểm tra, kiểu chữ int
# num_rows: số lượng ghế của từng phòng, kiểu chữ int
# num_seats: số ghế trên mỗi hàng, kiểu chữ int

#uotput: sơ đồ phòng học dạng ký tự * hoặc các thông báo lỗi tương ứng với từng bẫy dữ liệu

#Đề xuất giải pháp:
# sử dụng vòng lặp for để duyệt qua từng phòng học từ 1 đến num_rooms
# sử dụng cấu trúc điều kiện if/elif/else để kiểm tra tính hợp lệ của dữ liệu ngay sau khi nhập
# dùng lệnh Continue để bỏ qua phòng lỗi và lệnh break để dừng chương trình khi gặp lỗi nặng
# sử dụng vòng lặp lồng nhau (Nested loops) để in ra sơ dồ ma trận ghế.


# thiết kế thuật toán
"""
Bắt đầu
    Nhập num_rooms
    Nếu num_rooms <= 0 thì:
        in "só lượng phòng học không hợp lệ"
        kết thuc chương trình
    
    Lặp phòng từ 1 đến số phòng:
        Nhập só hàng, số ghế

        Nếu só hàng > 10 hoặc số ghế > 10
            in "Phòng quá lớn. Dừng nhập dữ liệu"
            dừng chương trình

        Nếu số hàng <= 0 hoặc số ghế <=0:
            in "Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này"
            Chuyển sang phòng tiếp theo 

        In sơ đồ phòng học:
            Lặp số hàng:
                In ra dòng gồm số ghế ký tự "*"

Kết thúc
"""

num_rooms = int(input("Nhập số lượng phòng học cần kiểm tra: "))

if num_rooms <= 0:
    print("Số lượng phòng học không hợp lệ!")
else: 
    
    stop_program = False

    for room_id in range(1, num_rooms + 1):
        if stop_program == True:
            break

        print(f"----Kiểm tra phòng học thứ {room_id}----")
        num_rows = int(input("Nhập số hàng ghế: "))
        num_seats = int(input("Nhập số ghế trên mỗi tháng: "))

        if num_rows > 10 or num_seats > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            stop_program = True
            continue

        if num_rows <= 0 or num_seats <= 10:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue
        
        print(f"Sơ đồ chỗ ngồi của phòng học {room_id}:")
        for i in range(1, num_rows + 1):
            print("*" * num_seats)