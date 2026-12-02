# Phân tích và thiết kế Vietjet Check-in CLI

Mỗi hành khách của chuyến VJ123 được lưu dưới dạng `[mã đặt chỗ, họ tên, hành lý ký gửi (kg)]`. Chương trình gọi `make_passengers()` một lần khi mở quầy để lấy bản sao danh sách sáu khách mẫu. Các mã đặt chỗ là duy nhất và danh sách luôn tăng dần theo mã.

## Đầu vào và đầu ra

| Chức năng | Đầu vào | Đầu ra và trường hợp biên |
| --- | --- | --- |
| 1. Xem danh sách | Chọn `1` xem toàn bộ, `2` xem k người đầu hoặc `3` xem k người cuối. Nhập k cho lựa chọn `2` hoặc `3`. | In danh sách được chọn, đánh số từ 1 và giữ nguyên thứ tự. Chế độ xem toàn bộ in thêm `Tổng: <n> hành khách`. Nếu k lớn hơn n thì in toàn bộ. Nếu k không phải số nguyên dương, in `Lỗi: Số hành khách phải là số nguyên dương`. |
| 2. Check-in | Nhập mã đặt chỗ, họ tên và số kg hành lý. | Bỏ khoảng trắng hai đầu của mã và họ tên, đổi mã thành chữ hoa. Chèn khách đúng thứ tự và in `Đã check-in <mã> ở vị trí <i>/<n>.` với i tính từ 1 và n là số khách sau khi chèn. Mã nhỏ nhất vào đầu, mã lớn nhất vào cuối. Các lỗi được liệt kê bên dưới. |
| 3. Tra cứu | Chọn `1` tìm tuần tự hoặc `2` tìm có dừng sớm, rồi nhập mã đặt chỗ. | In tên cách tìm và thông tin khách hoặc `không có <mã>`, kèm `(so sánh <số lần> mã).` Với mã sai định dạng, in `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số`. |
| 4. Thống kê hành lý | Chọn `4` ở menu chính. | In `Tổng hành lý: <tổng> kg. Vượt 20 kg: <số khách> hành khách.` Dữ liệu mẫu cho tổng 97 kg và 2 khách vượt 20 kg. Hành lý đúng 20 kg chỉ được cộng vào tổng. Danh sách rỗng cho tổng và số khách vượt ngưỡng đều bằng 0. |
| 5. Thoát | Chọn `5` ở menu chính. | In `Đóng quầy check-in. Chúc chuyến bay tốt đẹp!` rồi kết thúc chương trình. |

Thông báo lỗi check-in, với danh sách giữ nguyên trong mọi trường hợp:

- Mã sai định dạng, chẳng hạn `A1234` hoặc `AB12` → `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số`.
- Mã đã check-in, kể cả khi gõ thường → `Lỗi: Mã đặt chỗ <MÃ> đã check-in`.
- Họ tên rỗng hoặc chỉ có khoảng trắng → `Lỗi: Họ tên không được để trống`.
- Hành lý không phải số nguyên hoặc nằm ngoài đoạn từ 0 đến 40 → `Lỗi: Hành lý phải là số nguyên từ 0 đến 40 kg`. Hai giá trị 0 và 40 đều hợp lệ.

Khi nhập sai menu phụ, chương trình in `Lựa chọn không hợp lệ.` Khi nhập sai menu chính, chương trình in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## Luồng chương trình

1. Khởi tạo danh sách mẫu và hiển thị menu chính.
2. Đọc lựa chọn. Với chức năng xem hoặc tra cứu, đọc thêm lựa chọn ở menu phụ. Với chức năng check-in, đọc đủ ba trường. Với thống kê, duyệt danh sách hiện tại.
3. Các hàm trong `check_in.py` nhận dữ liệu qua tham số, trả kết quả hoặc báo `ValueError`. `main.py` đảm nhiệm việc nhập, in kết quả và hiển thị lỗi.
4. Sau mỗi thao tác hoặc lỗi nhập liệu, quay lại menu chính. Khi chọn `5`, in lời chào và thoát vòng lặp.

## Số lần so sánh khi tra cứu

Thứ tự mã mẫu là `AB123`, `BK207`, `CK310`, `DN452`, `HV518`, `QT609`. Mỗi bản ghi được xét tính là một lần so sánh mã, kể cả bản ghi làm cách tìm dừng sớm.

| Mã cần tìm | Kết quả | Tuần tự | Dừng sớm | Tiết kiệm | Điểm dừng của cách tìm có dừng sớm |
| --- | --- | ---: | ---: | ---: | --- |
| `DN452` | Có ở vị trí 4 | 4 | 4 | 0 | Gặp chính mã `DN452`. |
| `CA000` | Không có | 6 | 3 | 3 | `CK310` lớn hơn `CA000`. |
| `AA000` | Không có | 6 | 1 | 5 | `AB123` lớn hơn `AA000`. |
| `ZZ999` | Không có | 6 | 6 | 0 | Duyệt hết vì mọi mã đều nhỏ hơn `ZZ999`. |

Dừng sớm tiết kiệm bước khi mã cần tìm vắng mặt và chương trình gặp một mã lớn hơn trước phần tử cuối. Khi tìm thấy mã, cả hai cách đều dừng ở vị trí của mã đó. Khi điểm dừng là phần tử cuối hoặc mã cần tìm lớn hơn mọi mã trong danh sách, cả hai cách đều xét n phần tử. Thời gian xấu nhất của mỗi cách là **O(n)**, bộ nhớ phụ **O(1)**.

## Chi phí check-in và thống kê

- **Tìm vị trí chèn.** Duyệt từ đầu đến khi gặp mã trùng, gặp mã lớn hơn hoặc hết danh sách. Nếu chèn ở chỉ số j tính từ 0, bước tìm xét j + 1 mã khi j < n, hoặc n mã khi chèn cuối. Thời gian tìm xấu nhất là **O(n)**.
- **Chèn vào list.** Với n khách trước khi thêm, chèn tại chỉ số j phải dịch n − j phần tử sang phải. Chèn đầu dịch n phần tử, chèn cuối dịch 0 phần tử. Nếu list hết chỗ, Python có thể phải cấp phát lại vùng chứa. Toàn bộ thao tác check-in có thời gian xấu nhất là **O(n)**.
- **Thống kê hành lý.** Duyệt một lượt, cộng số kg vào biến tổng và tăng biến đếm khi số kg lớn hơn 20. Hai biến tích lũy và số biến tạm giữ nguyên về số lượng khi n tăng. Hàm không tạo danh sách phụ, sử dụng **O(1)** bộ nhớ phụ và **O(n)** thời gian.

Chạy chương trình bằng `python main.py` và tự kiểm tra bằng `python kiem_tra.py`.
