# Đề xuất và phân tích giải pháp: giá trung vị hai kênh

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| median_v1 | a, b: list giá đã sắp xếp tăng dần | Giá trung vị kiểu int hoặc float | Một list rỗng vẫn tính được; không thay đổi dữ liệu gốc |
| median_v2 | a, b: list giá đã sắp xếp tăng dần | Giá trung vị kiểu int hoặc float | Xử lý tổng chẵn, lẻ, một kênh hết sớm; không thay đổi dữ liệu gốc |
| median_line | a, b: list giá đã sắp xếp tăng dần | Chuỗi "Giá trung vị: X nghìn" | Hai list rỗng trả "Không có dữ liệu giá" |

### Các trường hợp đặc biệt

- Tổng số vé lẻ: lấy giá ở giữa.
- Tổng số vé chẵn: lấy trung bình cộng của hai giá giữa.
- Một kênh rỗng: tính trung vị của kênh còn lại.
- Hai kênh rỗng: trả về "Không có dữ liệu giá".
- Không thay đổi hai list đầu vào.
- Giá nguyên không hiển thị phần thập phân.
- Giá lẻ hiển thị một chữ số thập phân.

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

### Ý tưởng

Sử dụng hai con trỏ i và j để duyệt hai list đã sắp xếp.

So sánh hai giá tại vị trí i và j, chọn giá nhỏ hơn đưa vào list merged. Sau khi trộn xong, xác định trung vị dựa trên tổng số phần tử.

### Minh họa

a = [250, 260, 290, 310]

b = [240, 275, 280, 300]

List sau khi trộn:

[240, 250, 260, 275, 280, 290, 300, 310]

Tổng số vé: 8.

Hai giá ở giữa: 275 và 280.

Trung vị = (275 + 280) / 2 = 277.5.

### Giải thuật từng bước

- B1: Khởi tạo i = 0, j = 0 và list merged rỗng.
- B2: So sánh a[i] và b[j].
- B3: Nếu a[i] <= b[j], thêm a[i] vào merged và tăng i.
- B4: Ngược lại, thêm b[j] vào merged và tăng j.
- B5: Lặp lại đến khi một trong hai list hết phần tử.
- B6: Thêm các phần tử còn lại vào merged.
- B7: Tính vị trí giữa bằng n // 2.
- B8: Nếu tổng số phần tử lẻ, trả về phần tử giữa.
- B9: Nếu tổng số phần tử chẵn, trả về trung bình hai phần tử giữa.

### Độ phức tạp

- Thời gian: O(n + m).
- Bộ nhớ phụ: O(n + m).

Trong đó n là số phần tử của a, m là số phần tử của b.

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

### Ý tưởng

Sử dụng hai con trỏ i và j để duyệt hai list.

Không tạo list merged mà chỉ lưu hai giá trị gần nhất. Khi đã đi tới vị trí giữa, dừng lại và tính trung vị.

### Minh họa

a = [250, 260, 290, 310]

b = [240, 275, 280, 300]

Các giá được lấy lần lượt:

240, 250, 260, 275, 280.

Đã tới vị trí giữa cần thiết.

Hai giá giữa là 275 và 280.

Trung vị = (275 + 280) / 2 = 277.5.

### Giải thuật từng bước

- B1: Khởi tạo i = 0, j = 0.
- B2: Khởi tạo previous và current.
- B3: Tính tổng số phần tử n = len(a) + len(b).
- B4: Duyệt n // 2 + 1 lần.
- B5: Lưu current vào previous.
- B6: So sánh hai giá đang xét nếu cả hai list còn phần tử.
- B7: Chọn giá nhỏ hơn làm current và tăng con trỏ tương ứng.
- B8: Nếu một list hết phần tử, tiếp tục lấy giá từ list còn lại.
- B9: Nếu tổng số phần tử lẻ, trả về current.
- B10: Nếu tổng số phần tử chẵn, trả về (previous + current) / 2.

### Độ phức tạp

- Thời gian: O(n + m).
- Bộ nhớ phụ: O(1).

Giải pháp này chỉ duyệt đến giữa và không tạo list mới.

## 4. Số phép so sánh, bộ nhớ và số đo

### Quy ước đếm

Chỉ đếm phép so sánh giữa hai giá a[i] và b[j], không tính phép kiểm tra điều kiện vòng lặp.

### Giải pháp 1

Gọi n = len(a), m = len(b).

Khi hai list đều không rỗng, số phép so sánh tối đa là:

n + m - 1.

Bộ nhớ phụ chứa tối đa n + m phần tử.

Độ phức tạp bộ nhớ: O(n + m).

### Giải pháp 2

Số lần lấy phần tử:

(n + m) // 2 + 1.

Số phép so sánh giữa hai giá không vượt quá số lần lấy phần tử.

Khi một list hết sớm, không cần so sánh hai giá nữa.

Bộ nhớ phụ chỉ gồm các biến đếm và hai giá trị gần nhất.

Độ phức tạp bộ nhớ: O(1).

### Dữ liệu dùng để đo

Chọn:

a = [0, 2, 4, ..., 2n - 2]

b = [1, 3, 5, ..., 2n - 1]

Hai list xen kẽ nhau và có cùng số phần tử.

Với dữ liệu này:

- Giải pháp 1: 2n - 1 phép so sánh.
- Giải pháp 2: n + 1 phép so sánh khi n >= 2.

| n = m | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---:|---:|---|---|
| 1.000 | 1999 | 1001 | Chưa đo | Chưa đo |
| 2.000 | 3999 | 2001 | Chưa đo | Chưa đo |
| 4.000 | 7999 | 4001 | Chưa đo | Chưa đo |

Phiên bản Python: Chưa cập nhật.

Máy đo: Chưa cập nhật.

### Nhận xét

Giải pháp 2 thực hiện ít phép so sánh hơn trên dữ liệu xen kẽ.

Giải pháp 2 cũng sử dụng ít bộ nhớ phụ hơn do không tạo list merged.

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian | O(n + m), trộn toàn bộ | O(n + m), chỉ duyệt đến giữa |
| Bộ nhớ phụ (Big-O) | O(n + m) | O(1) |
| Kết quả đo | Chờ đo thực tế | Chờ đo thực tế |
| Dễ đọc, dễ bảo trì | Dễ hiểu, dễ kiểm tra | Cần chú ý hai con trỏ và hai giá giữa |
| Phù hợp bối cảnh | Phù hợp khi cần list đã trộn | Phù hợp khi chỉ cần trung vị nhiều lần |

## 6. Lựa chọn và lý do

Chọn giải pháp 2 cho hàm median_line.

Lý do:

- Không tạo thêm list chứa toàn bộ giá vé.
- Chỉ duyệt đến vị trí giữa.
- Tiết kiệm bộ nhớ.
- Phù hợp khi gọi hàng nghìn lần mỗi giờ.
- Không làm thay đổi dữ liệu đầu vào.

Giải pháp 1 phù hợp hơn khi cần toàn bộ danh sách giá đã trộn để phục vụ báo cáo khác.

## 7. Chạy tay ví dụ 4 + 4 vé

### Dữ liệu

a = [250, 260, 290, 310]

b = [240, 275, 280, 300]

Tổng số phần tử = 8.

Vị trí giữa: 3 và 4 (tính từ 0).

### Giải pháp 1

| Bước | i sau khi lấy | j sau khi lấy | Giá được lấy |
|---|---:|---:|---:|
| 1 | 0 | 1 | 240 |
| 2 | 1 | 1 | 250 |
| 3 | 2 | 1 | 260 |
| 4 | 2 | 2 | 275 |
| 5 | 2 | 3 | 280 |
| 6 | 3 | 3 | 290 |
| 7 | 3 | 4 | 300 |
| 8 | 4 | 4 | 310 |

List merged:

[240, 250, 260, 275, 280, 290, 300, 310]

Trung vị = (275 + 280) / 2 = 277.5.

### Giải pháp 2

| Bước | i sau khi lấy | j sau khi lấy | previous | current |
|---|---:|---:|---:|---:|
| 1 | 0 | 1 | 0 | 240 |
| 2 | 1 | 1 | 240 | 250 |
| 3 | 2 | 1 | 250 | 260 |
| 4 | 2 | 2 | 260 | 275 |
| 5 | 2 | 3 | 275 | 280 |

Dừng sau 5 lần lấy phần tử.

Trung vị = (275 + 280) / 2 = 277.5.

### Kết luận

Hai giải pháp đều trả về cùng kết quả là 277.5.

Giải pháp 2 không cần trộn toàn bộ 8 phần tử.