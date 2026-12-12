# Hồ sơ nhiệm vụ thiết kế (dự án đầu tư công)

Bộ công cụ và quy trình để Claude lập Hồ sơ nhiệm vụ thiết kế qua nhóm Zalo "268_QY_Nhiemvu".

Nội dung:
- `zalo/nhom.mjs`: mô-đun nhóm Zalo (lệnh `/moi`, `/tiep`, `/folder`, `/try`, `/list`, `/mau`, `/?`; nhận file; gọi Claude). Được `~/zalo-bot/listen.mjs` nạp.
- `zalo/config.example.json`: mẫu cấu hình. ID nhóm thật để trong `zalo/config.json` trên máy, không đưa lên Git.
- `scripts/`: công cụ đọc và sửa Excel, Word giữ định dạng mẫu (`doc_o.py`, `sua_o.py`, `thay_chu.py`, `xoa_dong_trong.py`).
- `tools/bo_cuc_van_ban.py`: chỉnh khoảng cách dòng, căn STT, gỡ nền vàng, ngắt trang trước Điều 3 (xem bên dưới).
- `CACH_LAM_VIEC.md`: quy trình và quy tắc đã thống nhất với người dùng.

Không đưa lên Git: `du_an/` (hồ sơ và file gốc của dự án), `mau/` (mẫu của nhóm), `zalo/config.json` (ID nhóm).
