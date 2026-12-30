# Trạng thái nộp nhanh – 31/12/2026

## Khuyến nghị

Nộp báo cáo theo nội dung đã hoàn thiện và ghi minh bạch rằng MIMIC-IV không truy cập được trong phạm vi nộp hiện tại. Không thay đổi tên đề tài, RQ1–RQ4 hoặc Outcome để chạy mô hình nhanh.

## Tái lập sau khi clone

- Thực hiện theo `README.md`.
- Script `src/data/download_challenge2012.py` tải và kiểm tra SHA-256 của Set A.
- Script `src/data/dataset_audit.py` tạo lại toàn bộ báo cáo audit.
- Bộ phụ thuộc được giới hạn ở `pandas>=2.0,<4.0`; đã chạy audit trên Windows với Python 3.12.10/pandas 3.0.6 và Python 3.14.5/pandas 3.1.2.
- Dry-run dependency resolver cho Python 3.10/Windows chọn pandas 2.3.3; chưa kiểm thử chạy audit thực tế trên Python 3.10.
- Đã kiểm tra end-to-end một shallow clone mới từ GitHub và chạy `setup.ps1`: tải/xác minh đủ 4000 file Set A, sau đó audit 4000 RecordID với 0 lỗi phân tích.
- Các lệnh Linux/macOS có trong README nhưng chưa được kiểm tra trên những hệ điều hành đó.

## Đã hoàn thành

- Tải Set A và Outcomes-a từ nguồn chính thức của PhysioNet.
- Giải nén, phân tích 4000 RecordID.
- Tạo báo cáo Dataset Audit tái lập.
- Xác nhận GATE 1 không đạt.
- Cập nhật bản thảo báo cáo để nêu rõ trạng thái thực nghiệm.
- Hoàn thiện giải thích phương pháp, giới hạn và kết luận không vượt quá bằng chứng audit.

## Kết quả audit

- 4000 RecordID.
- 3989 RecordID có ít nhất 24 giờ dữ liệu.
- 2529 RecordID có ít nhất một quan sát `MechVent=1`.
- 0 quan sát chuyển trạng thái `0 -> 1`.
- 0 quan sát chuyển trạng thái `1 -> 0`.
- 0 lỗi phân tích file.

## Quyết định khoa học

- Dừng dự báo khởi phát thở máy trên Challenge 2012.
- Không thay Outcome bằng tử vong trong viện.
- Không gộp MechVent với In-hospital death.
- Không báo cáo metric, SHAP hoặc cảnh báo giả.
- Tiếp tục Outcome tổng hợp chỉ trên MIMIC-IV sau khi được cấp quyền và audit dữ liệu.

## Nội dung cần nộp

1. [Bản Word cập nhật theo bố cục báo cáo hiện có](Bao_cao_TTTN_MIMIC_IV_cap_nhat_31_12_2026.docx).
2. Phần cơ sở lý thuyết và phương pháp.
3. Phần dataset audit Challenge 2012 và GATE 1.
4. Phần hạn chế do không truy cập được MIMIC-IV trong phạm vi nộp hiện tại.
5. Mã audit, bảng thống kê và nhật ký chạy.

Trước khi nộp, mở bản Word trong Microsoft Word, cập nhật mục lục/số trang nếu có, kiểm tra hình thức theo mẫu chính thức của Khoa và lưu lại.

**Rà soát mục lục ngày 30/12:** Theo xác nhận của người dùng, mục lục đã được cập nhật, trang cuối đã được kiểm tra và DOCX đã lưu. Bản lưu có tiêu đề “MỤC LỤC”, trường TOC tự động và metadata 118 trang. Chưa đối chiếu độc lập với mẫu định dạng chính thức của Khoa.

## MVP kỹ thuật synthetic

- `src/demo/synthetic_mvp.py` là demo kỹ thuật dùng chuỗi dấu hiệu sinh tồn synthetic có thể tái lập.
- Target `demo_target` không phải outcome lâm sàng; chương trình chỉ xác nhận baseline fit/predict, không tính metric hiệu năng nghiên cứu.
- Demo không thay thế dữ liệu Challenge 2012 hoặc MIMIC-IV và không làm thay đổi kết luận GATE 1.
- 2 unit test và CLI đã chạy thành công trong virtual environment sạch Windows/Python 3.12.10 và trên Python 3.14.5; resolver dry-run cho Python 3.10 chọn dependency tương thích. Linux/macOS chưa kiểm thử.
- Đoạn công khai giới hạn Synthetic MVP đã được bổ sung vào mục 3.1.9 của bản Word đã lưu; không đưa metric mô phỏng vào kết quả nghiên cứu.
