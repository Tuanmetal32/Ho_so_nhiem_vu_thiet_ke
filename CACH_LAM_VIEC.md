# Cách làm việc

## 1. Nhận và lưu file
- File thành viên gửi vào nhóm được lưu nguyên vẹn vào `du_an/NN. Ten/01. Goc/` (chỉ đọc, không sửa, không đổi tên).
- Bản sửa tạo file mới có hậu tố `fix01`, `fix02`... Không ghi đè bản đã lưu. Bản đầu không có hậu tố.
- Sau khi nhận file, bot xác nhận trong nhóm và, với file thông tin, dùng file đó để hoàn thiện hồ sơ.

## 2. Hoàn thiện hồ sơ theo mẫu
- Mẫu: "00. QD phe duyet NV du toan du an Lien Hoa mau.docx" (lưu trong `mau/`).
- Giữ nguyên định dạng mẫu, chỉ thay dữ liệu. Thay chữ bằng `scripts/thay_chu.py`, xoá dòng trống bằng `scripts/xoa_dong_trong.py`.
- Đọc Excel đầu vào: bỏ qua dòng, cột và sheet ẩn (`doc_o.py`, kiểm tra trạng thái ẩn trước khi dùng).
- Không tự suy đoán số liệu. Thiếu số liệu thì hỏi lại trong nhóm và nêu rõ mục nào còn trống.
- Mọi số liệu phải truy được về một ô cụ thể trong file gốc (ghi tên sheet và ô).
- LUÔN đối chiếu với file Excel người dùng gửi (sheet "Tổng mức đầu tư"). Dùng cột GIÁ TRỊ SAU THUẾ (cột J), không dùng cột trước thuế (H), trừ khi người dùng yêu cầu khác.
- Chỉ lấy các dòng hiển thị (bỏ dòng ẩn). Ví dụ với Lưu Khê: khảo sát địa hình (3.1) cộng nhà tạm khảo sát (3.2), lập BCKTKT (3.3), thẩm tra BCKTKT (3.4), phí thẩm định dự án (4.2).

## 3. Đối chiếu tổng dự toán
- Cộng các mục từ ô đã kiểm tra, ghi rõ tổng trước khi làm tròn.
- Làm tròn đến nghìn đồng như mẫu. Nếu tổng chính xác và tổng đã làm tròn khác nhau thì nêu cả hai.

## 4. Bố cục văn bản Word (Quyết định)
Các yêu cầu đã được người phụ trách nêu, áp dụng cho mọi hồ sơ:
- Lề: trên 2 cm, dưới 2 cm, trái 3 cm, phải 2 cm (theo mẫu).
- Không để bảng tách sang hai trang. Mỗi bảng giữ trọn một trang (`cantSplit` và `keepNext`).
- Không để chữ ký đứng một mình. Điều cuối và khối chữ ký đi cùng nhau.
- Không để khoảng trắng lớn. Chỉnh khoảng cách dòng để trang gần đầy đến lề dưới 2 cm. Giãn dòng vừa phải, không giãn quá mức.
- STT trong bảng căn giữa ở TẤT CẢ các dòng, kể cả dòng tiêu đề.
- Không còn nền vàng (`w:highlight`) trong bản gửi. Trước khi gửi, quét toàn bộ `w:highlight` và `w:shd` màu vàng trong `word/document.xml` và không gửi nếu còn.
- Kiểm tra bằng LibreOffice (chuyển sang PDF, đọc số trang và vị trí từng đoạn). Word có thể hiển thị khác một chút nên người dùng xác nhận lần cuối.

## 5. Gửi file vào nhóm
- Trước khi gửi, kiểm tra công việc đang mở trong `du_an/.state.json` (`active`). File gửi phải thuộc đúng công việc đang mở, và lời nhắn phải nêu đúng tên dự án.
- Nếu người dùng đã chuyển sang dự án khác thì dừng gửi, báo lại và chờ xác nhận.

- Đặt yêu cầu JSON vào `du_an/.lenh/` với `{"viec":"gui_file","file":"<đường dẫn tương đối>","msg":"<lời nhắn>"}`. Bot gửi qua kết nối đang chạy.
- Bot không báo lỗi gửi thì coi là đã gửi. Người dùng xác nhận hiển thị trong nhóm.
- Nhắn chữ vào nhóm: `{"viec":"noi","text":"..."}`.

## 6. Quy tắc nhóm Zalo
- Khi người phụ trách bảo làm việc trong một nhóm Zalo thì phải nối bot vào nhóm đó (xem skill quy-tac-zalo-nhom).
- Chữ nhỏ (f_13) trong các tin nhóm, xưng "em", gọi "mọi người".
- Không gửi thông tin nhạy cảm (mật khẩu, số tài khoản, CCCD, OTP) vào nhóm.

## 7. Không bôi vàng trong file kết quả
- File gửi nhóm (`03. Ket qua`) không có chữ bôi vàng. Nền vàng chỉ dùng để đánh dấu khi làm việc nháp, phải gỡ trước khi gửi.
- Kiểm tra bằng cách đếm `w:highlight` trong `word/document.xml` của bản gửi, kết quả phải bằng 0.
