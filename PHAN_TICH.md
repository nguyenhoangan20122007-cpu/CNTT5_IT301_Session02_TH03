Danh sách hành khách của chuyến VJ123 được xếp tăng dần theo mã đặt chỗ. Mỗi hành khách được lưu dưới dạng [mã đặt chỗ, họ tên, hành lý ký gửi (kg)]. Khi khởi động, chương trình gọi make_passengers() để lấy bản sao danh sách sáu hành khách mẫu.

Chức năng 1 – Xem danh sách

Người dùng chọn xem toàn bộ, xem k người đầu hoặc xem k người cuối. Với hai lựa chọn sau, chương trình yêu cầu nhập k. Danh sách được in theo thứ tự mã đặt chỗ và đánh số từ 1. Khi xem toàn bộ, chương trình in thêm dòng Tổng: <n> hành khách. Nếu k lớn hơn số khách hiện có, chương trình in tất cả. Nếu k không phải số nguyên dương, chương trình in Lỗi: Số hành khách phải là số nguyên dương.

Chức năng 2 – Check-in hành khách

Người dùng nhập mã đặt chỗ, họ tên và số kg hành lý ký gửi. Chương trình bỏ khoảng trắng ở hai đầu mã và họ tên, đồng thời chuyển mã sang chữ in hoa. Nếu dữ liệu hợp lệ, chương trình chèn khách trước mã đầu tiên lớn hơn mã mới. Nếu mã nhỏ hơn mọi mã hiện có thì chèn ở vị trí 1. Nếu mã lớn hơn mọi mã hiện có thì chèn vào cuối. Kết quả được in theo mẫu Đã check-in <mã> ở vị trí <i>/<n>. Trong đó i tính từ 1 và n là số khách sau khi chèn.

Nếu mã sai định dạng, chẳng hạn A1234 hoặc AB12, chương trình in Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số.
Nếu mã đã tồn tại, chương trình in Lỗi: Mã đặt chỗ <MÃ> đã check-in.
Nếu họ tên trống hoặc chỉ chứa khoảng trắng, chương trình in Lỗi: Họ tên không được để trống.
Nếu hành lý không phải số nguyên hoặc nằm ngoài khoảng từ 0 đến 40, chương trình in Lỗi: Hành lý phải là số nguyên từ 0 đến 40 kg. Hai giá trị 0 và 40 đều hợp lệ.
Danh sách giữ nguyên trong mọi trường hợp trên.

Chức năng 3 – Tra cứu mã đặt chỗ

Người dùng chọn tìm tuần tự hoặc tìm có dừng sớm rồi nhập mã đặt chỗ. Chương trình chuẩn hóa mã và kiểm tra định dạng trước khi tìm. Nếu mã sai định dạng, chương trình in Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số. Với mã hợp lệ, chương trình in thông tin hành khách hoặc không có <mã>, kèm số lần so sánh mã. Mỗi hành khách được xét tính là một lần so sánh.

Chức năng 4 – Thống kê hành lý

Người dùng chọn mục 4 ở menu chính. Chương trình in tổng số kg hành lý và số hành khách mang hơn 20 kg. Với dữ liệu mẫu, kết quả là Tổng hành lý: 97 kg. Vượt 20 kg: 2 hành khách. Hành lý đúng 20 kg được cộng vào tổng nhưng không tính vào số khách vượt ngưỡng. Nếu danh sách rỗng, cả hai kết quả đều bằng 0.

Chức năng 5 – Thoát

Khi người dùng chọn mục 5, chương trình in Đóng quầy check-in. Chúc chuyến bay tốt đẹp! rồi kết thúc.

Xử lý lựa chọn menu sai

Nếu người dùng nhập sai ở menu phụ, chương trình in Lựa chọn không hợp lệ. Nếu nhập sai ở menu chính, chương trình in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. Sau khi báo lỗi, chương trình hiển thị lại menu chính.

Luồng chương trình

Khởi tạo danh sách mẫu rồi hiển thị menu chính. Đọc lựa chọn và hỏi thêm dữ liệu theo chức năng. Các hàm trong check_in.py nhận dữ liệu qua tham số và trả kết quả hoặc báo ValueError. main.py nhận dữ liệu từ bàn phím, gọi hàm nghiệp vụ rồi in kết quả hoặc thông báo lỗi. Sau mỗi thao tác, chương trình quay lại menu chính cho đến khi người dùng chọn thoát.

So sánh hai cách tìm trên sáu hành khách mẫu

DN452 có ở vị trí 4. Tìm tuần tự xét 4 mã, tìm có dừng sớm xét 4 mã, tiết kiệm 0 lần.
CA000 không có trong danh sách. Tìm tuần tự xét 6 mã, tìm có dừng sớm xét 3 mã và dừng ở CK310, tiết kiệm 3 lần.
AA000 không có trong danh sách. Tìm tuần tự xét 6 mã, tìm có dừng sớm xét 1 mã và dừng ở AB123, tiết kiệm 5 lần.
ZZ999 không có trong danh sách. Cả hai cách đều xét 6 mã, tiết kiệm 0 lần.

Dừng sớm có lợi khi mã cần tìm không tồn tại và chương trình gặp mã lớn hơn trước phần tử cuối. Khi tìm thấy mã, hai cách đều dừng ở vị trí của mã đó. Khi mã cần tìm lớn hơn tất cả các mã trong danh sách, hoặc mã lớn hơn đầu tiên nằm ở cuối, cả hai cách đều phải xét hết danh sách. Thời gian xấu nhất của mỗi cách là O(n), với bộ nhớ phụ O(1).

Chi phí check-in và thống kê

Với n là số khách trước khi thêm và j là chỉ số chèn tính từ 0, bước tìm vị trí xét j + 1 mã nếu chèn trước một phần tử hiện có, hoặc n mã nếu chèn cuối. Bước chèn phải dịch n − j phần tử sang phải. Chèn đầu phải dịch n phần tử, còn chèn cuối không phải dịch phần tử nào. Python có thể cần cấp phát lại vùng chứa nếu list hết chỗ. Toàn bộ thao tác check-in có thời gian xấu nhất là O(n).

Thống kê hành lý duyệt danh sách một lần. Mỗi lượt, chương trình cộng số kg vào biến tổng và tăng biến đếm nếu hành lý vượt 20 kg. Số biến sử dụng không tăng theo số khách và chương trình không tạo danh sách phụ. Vì vậy, thống kê có thời gian O(n) và bộ nhớ phụ O(1).
