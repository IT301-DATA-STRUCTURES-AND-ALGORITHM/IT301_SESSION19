# Phân tích và thiết kế: bộ sắp xếp kết quả tìm chuyến

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `merge_sort_by` | items: list, key: function | List mới được sắp xếp tăng dần theo key | List rỗng trả []; một phần tử trả list mới; bằng nhau giữ thứ tự ban đầu |
| `sort_trips` | trips: list các tuple, criterion: str | List chuyến mới theo tiêu chí | Chuẩn hóa tiêu chí; tiêu chí sai trả thông báo lỗi; không thay đổi list gốc |
| `summary` | trips: list các tuple, criterion: str | Chuỗi gồm tiêu chí và danh sách mã chuyến | List rỗng trả "Không có chuyến"; tiêu chí sai trả thông báo lỗi |

Mỗi chuyến có cấu trúc:
(mã chuyến, giờ khởi hành, giá, điểm đánh giá).

Các tiêu chí:
- Giá tăng: sắp xếp theo cột giá tăng dần.
- Giờ sớm: sắp xếp theo cột giờ tăng dần.
- Đánh giá cao: sắp xếp theo cột điểm giảm dần.

## 2. Giải thuật merge_sort_by và lưu đồ

### Các bước thực hiện

- B1: Kiểm tra số lượng phần tử. Nếu có 0 hoặc 1 phần tử, trả về bản sao của list.
- B2: Xác định vị trí giữa bằng len(items) // 2.
- B3: Chia list thành hai nửa left và right.
- B4: Gọi đệ quy merge_sort_by cho hai nửa.
- B5: Khởi tạo result, i và j.
- B6: So sánh khóa của hai phần tử đang xét.
- B7: Nếu khóa bên trái nhỏ hơn hoặc bằng bên phải, thêm phần tử bên trái vào result. Ngược lại, thêm phần tử bên phải.
- B8: Lặp lại đến khi một trong hai nửa hết phần tử.
- B9: Thêm các phần tử còn lại vào result.
- B10: Trả về result.

### Lưu đồ

```mermaid
flowchart TD
    A[Bắt đầu] --> B{Số phần tử <= 1?}
    B -- Có --> C[Trả về bản sao]
    B -- Không --> D[Chia list thành hai nửa]
    D --> E[Đệ quy sắp xếp hai nửa]
    E --> F[Khởi tạo result, i, j]
    F --> G{Cả hai nửa còn phần tử?}
    G -- Có --> H{Khóa trái <= khóa phải?}
    H -- Có --> I[Thêm phần tử trái, tăng i]
    H -- Không --> J[Thêm phần tử phải, tăng j]
    I --> G
    J --> G
    G -- Không --> K[Thêm các phần tử còn lại]
    K --> L[Trả về result]
```

### Tính ổn định

Dòng code bảo đảm tính ổn định:

```python
if key(left[i]) <= key(right[j]):
```

Khi hai phần tử có khóa bằng nhau, thuật toán chọn phần tử bên trái trước. Vì vậy, các chuyến bằng nhau vẫn giữ thứ tự mở bán ban đầu.

## 3. Chiều giảm mà vẫn ổn định

Với ba chuyến có cùng điểm 4.6:

Thứ tự ban đầu:

FT105, FT103, FT110

### Cách 1: Đổi dấu khóa

```python
merge_sort_by(trips, lambda trip: -trip[3])
```

Các khóa tương ứng đều bằng -4.6.

Kết quả:

FT105, FT103, FT110

Thứ tự ban đầu được giữ nguyên.

### Cách 2: Xếp tăng rồi đảo ngược

Sau khi xếp tăng, ba chuyến bằng điểm vẫn có thứ tự:

FT105, FT103, FT110

Nếu đảo ngược toàn bộ kết quả, thứ tự tương đối của ba chuyến sẽ thành:

FT110, FT103, FT105

Cách này làm mất tính ổn định.

### Kết luận

Chọn phương pháp đổi dấu khóa để xếp giảm dần mà vẫn bảo đảm tính ổn định.

## 4. Cây chia và các lần trộn (giá tăng)

### Dữ liệu ban đầu

| Mã chuyến | Giá |
|---|---:|
| FT105 | 290 |
| FT101 | 250 |
| FT108 | 290 |
| FT103 | 250 |
| FT102 | 310 |
| FT110 | 275 |

### Cây chia

```text
                  [105, 101, 108, 103, 102, 110]
                            |
               ---------------------------
               |                         |
       [105, 101, 108]           [103, 102, 110]
               |                         |
         -------------             -------------
         |           |             |           |
       [105]     [101,108]       [103]     [102,110]
                     |                         |
                 ---------                 ---------
                 |       |                 |       |
               [101]   [108]             [102]   [110]
```

### Các lần trộn

Lần 1:

[FT101] + [FT108]

Kết quả: [FT101, FT108]

Lần 2:

[FT105] + [FT101, FT108]

Kết quả: [FT101, FT105, FT108]

Lần 3:

[FT102] + [FT110]

Kết quả: [FT110, FT102]

Lần 4:

[FT103] + [FT110, FT102]

Kết quả: [FT103, FT110, FT102]

Lần 5:

[FT101, FT105, FT108] + [FT103, FT110, FT102]

Kết quả:

[FT101, FT103, FT110, FT105, FT108, FT102]

### Kết quả cuối cùng

| Mã chuyến | Giá |
|---|---:|
| FT101 | 250 |
| FT103 | 250 |
| FT110 | 275 |
| FT105 | 290 |
| FT108 | 290 |
| FT102 | 310 |

FT101 đứng trước FT103 và FT105 đứng trước FT108 vì các chuyến này bằng giá nhưng được mở bán trước.

## 5. Bộ dữ liệu thử

Gọi TRIPS là danh sách sáu chuyến trong kịch bản chạy thử.

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| summary(TRIPS, "giá tăng") | giá tăng: FT101, FT103, FT110, FT105, FT108, FT102 | Chưa chạy |
| summary(TRIPS, "giờ sớm") | giờ sớm: FT101, FT108, FT102, FT103, FT110, FT105 | Chưa chạy |
| summary(TRIPS, "đánh giá cao") | đánh giá cao: FT108, FT101, FT102, FT105, FT103, FT110 | Chưa chạy |
| summary(TRIPS, "  GIÁ TĂNG ") | giá tăng: FT101, FT103, FT110, FT105, FT108, FT102 | Chưa chạy |
| summary(TRIPS, "mới nhất") | Tiêu chí không hợp lệ: mới nhất | Chưa chạy |
| summary([], "giờ sớm") | Không có chuyến | Chưa chạy |
| sort_trips([TRIPS[0]], "đánh giá cao") | [("FT105", "13:00", 290, 4.6)] | Chưa chạy |
| sort_trips(TRIPS, " Rẻ ") | Tiêu chí không hợp lệ: rẻ | Chưa chạy |
| sort_trips(TRIPS, "giá tăng") với 20000 chuyến | Đúng thứ tự, ổn định, dưới 2 giây | Chưa chạy |

Sau khi gọi hàm, danh sách TRIPS ban đầu phải được giữ nguyên.

## 6. Độ phức tạp

### Độ phức tạp thời gian

Merge sort chia danh sách thành hai nửa và trộn lại.

- Số tầng chia: O(log n).
- Chi phí trộn ở mỗi tầng: O(n).
- Độ phức tạp thời gian: O(n log n).

Hàm sort_trips sử dụng merge sort nên có độ phức tạp thời gian O(n log n), với giả định thao tác lấy khóa có độ phức tạp O(1).

### Độ phức tạp bộ nhớ

Merge sort sử dụng các list phụ để chia và trộn.

- Bộ nhớ phụ: O(n).
- Ngăn xếp đệ quy: O(log n).
- Tổng bộ nhớ phụ: O(n).

### So sánh với Insertion sort

Với n = 20000:

Merge sort:

n * log2(n)

= 20000 * 14.2877

≈ 285754

Đây là ước lượng theo n log2(n), không phải số phép so sánh chính xác.

Insertion sort trong trường hợp xấu nhất:

n * (n - 1) / 2

= 20000 * 19999 / 2

= 199990000 phép so sánh.

| Thuật toán | Độ phức tạp xấu nhất | Số phép so sánh |
|---|---|---:|
| Merge sort | O(n log n) | Khoảng 285754 theo ước lượng n log2(n) |
| Insertion sort | O(n²) | 199990000 |

### Kết luận

Merge sort phù hợp hơn với dữ liệu lớn vì số phép so sánh tăng chậm hơn so với Insertion sort trong trường hợp xấu nhất.

Ngoài ra, Merge sort ổn định, giúp giữ đúng thứ tự mở bán của các chuyến có cùng tiêu chí.