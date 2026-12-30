# Trạng thái nộp nhanh – 31/12/2026

## Khuyến nghị

Nộp báo cáo theo nội dung đã hoàn thiện và ghi minh bạch rằng MIMIC-IV không truy cập được trong phạm vi nộp hiện tại. Không thay đổi tên đề tài, RQ1–RQ4 hoặc Outcome để chạy mô hình nhanh.

## Tái lập sau khi clone

- Thực hiện theo `README.md`.
- Script `src/data/download_challenge2012.py` tải và kiểm tra SHA-256 của Set A.
- Script `src/data/dataset_audit.py` tạo lại toàn bộ báo cáo audit.
- `requirements.txt` gồm `pandas>=2.0,<4.0` cho audit và `scikit-learn>=1.5,<2.0` cho Synthetic MVP.
- Audit đã chạy trên Windows với Python 3.12.10/pandas 3.0.6 và Python 3.14.5/pandas 3.1.2.
- Synthetic MVP tests/CLI đã chạy trong virtual environment sạch Windows/Python 3.12.10 với pandas 3.1.2/scikit-learn 1.10.0 và trên Python 3.14.5/scikit-learn 1.9.0.
- Dependency resolver dry-run hiện tại cho Python 3.10/Windows chọn pandas 2.3.3/scikit-learn 1.7.2; chưa chạy trực tiếp trên Python 3.10.
- Shallow clone và `setup.ps1` đã được kiểm chứng trước khi thêm scikit-learn; sau thay đổi, cài requirements và chạy MVP trong virtual environment sạch thành công trên Python 3.12.
- Linux/macOS chưa được kiểm tra.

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
- Outcome tổng hợp chưa được kiểm chứng vì MIMIC-IV không sử dụng được trong phạm vi báo cáo; không thay thế bằng outcome không tương đương trên Challenge 2012.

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
- Target `demo_target` được sinh từ biến synthetic tiềm ẩn, không phải outcome lâm sàng. Dữ liệu được quy định minh họa trong code, không hiệu chỉnh theo phân phối Challenge 2012/MIMIC-IV.
- Kết quả JSON: `reports/synthetic_mvp/synthetic_demo_metrics.json`; accuracy 0.730, ROC-AUC 0.798, Average Precision 0.812, precision 0.727, recall 0.769, F1 0.748. Đây là số liệu synthetic-only, phụ thuộc cơ chế sinh dữ liệu và không ước lượng hiệu năng lâm sàng.
- Demo không thay thế dữ liệu Challenge 2012 hoặc MIMIC-IV và không làm thay đổi kết luận GATE 1.
- 3 unit test và CLI đã chạy thành công trong virtual environment sạch Windows/Python 3.12.10 và trên Python 3.14.5; resolver dry-run cho Python 3.10 chọn dependency tương thích. Linux/macOS chưa kiểm thử.
- Bản Word hiện có câu “không tính metric hiệu năng” từ phiên bản demo trước. Cần thay câu đó bằng phần mô tả và metric synthetic-only mới trong mục 3.1.9; không đưa các metric này vào phần đánh giá mô hình lâm sàng ở mục 3.2.
