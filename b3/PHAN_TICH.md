
# Phân tích và thiết kế: check-in Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem toàn bộ | Lựa chọn 1 | In danh sách và tổng số hành khách | Danh sách rỗng thì chỉ có tổng 0 hành khách |
| 1. Xem k người đầu | Lựa chọn 2, k (chuỗi số nguyên dương) | In k hành khách đầu | k sai: Lỗi: Số hành khách phải là số nguyên dương |
| 1. Xem k người cuối | Lựa chọn 3, k (chuỗi số nguyên dương) | In k hành khách cuối theo thứ tự tăng dần | k sai: Lỗi: Số hành khách phải là số nguyên dương |
| 2. Check-in | Mã đặt chỗ, họ tên, hành lý (chuỗi) | Thêm khách đúng vị trí, in vị trí và tổng số khách | Mã sai định dạng, mã trùng, tên trống hoặc hành lý không hợp lệ thì in Lỗi: kèm thông báo |
| 3. Tìm tuần tự | Lựa chọn 1, mã đặt chỗ | In hành khách hoặc không có mã, kèm số lần so sánh | Mã sai định dạng thì báo lỗi |
| 3. Tìm có dừng sớm | Lựa chọn 2, mã đặt chỗ | In hành khách hoặc không có mã, kèm số lần so sánh | Mã sai định dạng thì báo lỗi |
| 4. Thống kê hành lý | Không có | In tổng kg và số khách vượt 20 kg | Danh sách rỗng trả về 0 kg và 0 khách |
| Menu phụ | Lựa chọn dạng chuỗi | Thực hiện chức năng tương ứng | Lựa chọn sai: Lựa chọn không hợp lệ. |
| Menu chính | Lựa chọn dạng chuỗi | Thực hiện chức năng tương ứng | Lựa chọn sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

### Các trường hợp kiểm tra dữ liệu

- Mã đặt chỗ hợp lệ gồm đúng 2 chữ cái và 3 chữ số.
- Mã nhập chữ thường được chuyển thành chữ hoa.
- Mã đã check-in không được thêm lần nữa.
- Họ tên không được để trống.
- Hành lý phải là số nguyên từ 0 đến 40 kg.
- Số hành khách cần xem phải là số nguyên dương.
- Khi dữ liệu check-in sai, danh sách hành khách không thay đổi.

## 2. Luồng chương trình

### Chức năng 1: Xem danh sách

1. Hiển thị menu phụ.
2. Người dùng chọn xem toàn bộ, k người đầu hoặc k người cuối.
3. Nếu chọn xem toàn bộ thì in tất cả hành khách.
4. Nếu chọn xem đầu hoặc cuối thì nhập k.
5. Kiểm tra k là số nguyên dương.
6. Lấy danh sách cần xem và in ra màn hình.

### Chức năng 2: Check-in hành khách

1. Nhập mã đặt chỗ, họ tên và số kg hành lý.
2. Chuẩn hóa và kiểm tra mã đặt chỗ.
3. Kiểm tra mã đã tồn tại hay chưa.
4. Kiểm tra họ tên không được trống.
5. Kiểm tra hành lý là số nguyên từ 0 đến 40.
6. Tìm vị trí thích hợp theo thứ tự mã tăng dần.
7. Chèn hành khách vào vị trí đó.
8. In vị trí check-in thành công.

### Chức năng 3: Tra cứu mã đặt chỗ

1. Hiển thị menu phụ.
2. Chọn tìm tuần tự hoặc tìm có dừng sớm.
3. Nhập mã đặt chỗ và chuẩn hóa mã.
4. Thực hiện thuật toán tương ứng.
5. In kết quả và số lần so sánh mã.

### Chức năng 4: Thống kê hành lý

1. Khởi tạo tổng kg bằng 0.
2. Khởi tạo số hành khách vượt 20 kg bằng 0.
3. Duyệt lần lượt từng hành khách.
4. Cộng số kg vào tổng.
5. Nếu hành lý lớn hơn 20 kg thì tăng biến đếm.
6. In kết quả thống kê.

### Chức năng 5: Thoát

In thông báo đóng quầy và kết thúc vòng lặp menu.

## 3. Số lần so sánh của hai cách tìm

Danh sách mẫu có 6 mã theo thứ tự:

AB123, BK207, CK310, DN452, HV518, QT609.

| Mã | Tìm tuần tự | Tìm có dừng sớm |
|---|---:|---:|
| DN452 | 4 | 4 |
| CA000 | 6 | 3 |
| AA000 | 6 | 1 |
| ZZ999 | 6 | 6 |

### Nhận xét

- Với DN452, cả hai cách đều cần 4 lần so sánh vì mã nằm ở vị trí thứ 4.
- Với CA000, tìm tuần tự phải kiểm tra đủ 6 mã. Tìm có dừng sớm chỉ cần 3 lần vì gặp CK310 lớn hơn CA000.
- Với AA000, tìm có dừng sớm chỉ cần 1 lần vì AB123 đã lớn hơn AA000.
- Với ZZ999, cả hai cách đều phải duyệt hết 6 mã vì ZZ999 lớn hơn tất cả mã trong danh sách.

Tìm có dừng sớm có lợi khi mã cần tìm nhỏ hơn một mã đang xét và chắc chắn không tồn tại ở phía sau. Nếu mã lớn hơn tất cả mã trong danh sách thì không tiết kiệm số lần so sánh.

### Big-O

Gọi n là số hành khách.

- Tìm tuần tự: trường hợp tốt nhất O(1), trường hợp xấu nhất O(n).
- Tìm có dừng sớm: trường hợp tốt nhất O(1), trường hợp xấu nhất O(n).

Cả hai đều có độ phức tạp thời gian xấu nhất là O(n). Tìm có dừng sớm có thể giảm số lần so sánh trong nhiều trường hợp nhờ danh sách đã được sắp xếp.

## 4. Chi phí check-in giữ thứ tự; bộ nhớ phụ của thống kê

### Chi phí check-in

Gọi n là số hành khách trước khi thêm.

- Tìm vị trí chèn: trong trường hợp xấu nhất phải duyệt n phần tử, có độ phức tạp O(n).
- Chèn hành khách vào list: trong trường hợp xấu nhất phải dịch chuyển n phần tử, có độ phức tạp O(n).
- Tổng thời gian check-in trong trường hợp xấu nhất là O(n).

Nếu mã nhỏ hơn tất cả mã đang có, hành khách được chèn vào vị trí đầu tiên.
Nếu mã lớn hơn tất cả mã đang có, hành khách được chèn vào cuối danh sách.

### Bộ nhớ phụ của thống kê

Hàm baggage_stats chỉ sử dụng hai biến đếm:
- total_kg: lưu tổng số kg hành lý.
- over_limit: lưu số hành khách có hành lý vượt 20 kg.

Hàm duyệt trực tiếp danh sách hành khách, không tạo danh sách phụ.

Vì chỉ sử dụng một số biến có kích thước cố định nên bộ nhớ phụ là O(1).
