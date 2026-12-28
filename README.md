# Hải trình Vè các lái

Trang web: https://tuongphanbase.github.io/ve-cac-lai/

Bản đồ bờ biển từ Huế vào Sài Gòn. Cuộn tới câu nào của bài Vè các lái (bản hát vô, 182 câu), chiếc ghe bầu chạy tới chỗ câu đó nhắc.

Bài nhắc 190 chỗ: 95 chỗ ghim đúng nơi, 25 chỗ ghim gần đúng theo xã hoặc theo vùng, 1 chỗ là đoán, 69 chỗ chưa ghim. Chỗ nào chưa tìm được vị trí, hoặc các nguồn trái nhau, thì trang ghi rõ là chưa ghim. Tên xã, huyện, tỉnh theo cách gọi trước khi sáp nhập năm 2025.

## Tệp

- `index.html`: cả trang, một tệp, mở thẳng được. Ngoài phông chữ Google Fonts thì không gọi ra ngoài.
- `ma/`: nguồn để dựng lại trang.
  - `ve.txt`: lời vè, mỗi dòng một câu.
  - `chu-thich.json`: địa danh, lời giải thích và toạ độ.
  - `du-lieu.py`: các chỗ sửa vị trí, đường thuyền; ghép thành `du-lieu.json`.
  - `bo-bien.json`: bờ biển.
  - `tao-trang.py`, `kieu.css`, `trang.js`: dựng `index.html`.
- `thu/`: kiểm thử.
- `giay-phep/NGUON.md`: nguồn và giấy phép.

Đừng sửa tay `index.html`. Sửa trong `ma/` rồi dựng lại (cần Python 3, không cần cài thêm gì):

    cd ma && python3 du-lieu.py && python3 tao-trang.py

Kiểm thử (cần Node 18 trở lên):

    node --test thu/kiem.test.js

## Nguồn

Lời vè là văn học dân gian, chép từ [Ca dao Mẹ](https://cadao.me/ve/ve-cac-lai-hat-vo/), chưa đối chiếu với sách in; trang đó không ghi điều kiện dùng lại. Lời giải thích tự viết. Toạ độ từ Ca dao Mẹ, Wikipedia (CC BY-SA 4.0) và GeoNames (CC BY 4.0). Bờ biển từ Natural Earth (phạm vi công cộng). Chi tiết ở `giay-phep/NGUON.md`.
