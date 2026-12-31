# Trạng thái nộp nhanh – 31/12/2026

## Khuyến nghị

Nộp báo cáo trong phạm vi nghiên cứu phương pháp và Synthetic MVP kỹ thuật, nêu rõ MIMIC-IV vẫn đang chờ phê duyệt và chưa có kết quả trên bệnh nhân. Không trình bày báo cáo này như một nghiên cứu đã xác nhận hiệu quả lâm sàng. Không thay đổi tên đề tài, RQ1–RQ4 hoặc Outcome để chạy mô hình nhanh.

## Đánh giá mức độ hoàn thiện

- Đã hoàn thành: cơ sở lý luận và thiết kế phương pháp; Dataset Audit Challenge 2012; kết luận GATE 1; Synthetic MVP tái lập với 800 đối tượng, ba cấu hình, chia holdout theo đối tượng, metric và bảng cohort đã chuẩn bị; kiểm thử CLI/unit test.
- Đã bổ sung vào bản Word: bảng kết quả Synthetic MVP thay cho bảng trống; bảng nguồn dữ liệu phân biệt MIMIC-IV đang chờ phê duyệt, Challenge 2012 chỉ dùng audit và dữ liệu synthetic chỉ dùng kiểm thử kỹ thuật; loại bỏ các mô tả cũ không có đầu ra tái lập về Challenge 2019/MIMIC-IV Demo.
- Chưa đạt phạm vi nghiên cứu lâm sàng: MIMIC-IV đang chờ phê duyệt, Challenge 2012 không qua GATE 1; do đó không có đánh giá trên bệnh nhân, SHAP lâm sàng, chỉ số cảnh báo theo sự kiện hoặc nguyên mẫu clinical đã kiểm chứng.
- Kết luận nộp bài: có thể trình bày như một báo cáo phương pháp kèm kiểm thử kỹ thuật synthetic có giới hạn rõ ràng. Nếu tiêu chí chấm bắt buộc có kết quả mô hình trên bệnh nhân, yêu cầu đó chưa được đáp ứng và không thể thay bằng metric synthetic.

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
- Không báo cáo metric, SHAP hoặc cảnh báo synthetic như kết quả lâm sàng.
- Outcome tổng hợp chưa được kiểm chứng vì quyền MIMIC-IV vẫn đang chờ phê duyệt; giữ đây là hướng nghiên cứu tương lai, không thay bằng outcome không tương đương trên Challenge 2012.
- Giai đoạn 2 trên dữ liệu lâm sàng vẫn `BLOCKED_BY_GATE_1`; không tạo nhãn MechVent từ giá trị thiếu hoặc tự thay outcome.
- Nhánh chuẩn bị kỹ thuật synthetic đã sinh target 6 giờ, trích xuất current/temporal features và xuất bảng train/holdout (`prepared_synthetic_cohort.csv`, 800 hàng, 23 cột); đây không phải hoàn thành Giai đoạn 2 lâm sàng.

## Nội dung cần nộp

1. [Bản Word cập nhật theo bố cục báo cáo hiện có](Bao_cao_TTTN_MIMIC_IV_cap_nhat_31_12_2026.docx).
2. Phần cơ sở lý thuyết và phương pháp.
3. Phần dataset audit Challenge 2012 và GATE 1.
4. Phần hạn chế: MIMIC-IV đang chờ phê duyệt; thực nghiệm trên bộ dữ liệu này là hướng phát triển tương lai.
5. Mã audit, bảng thống kê và nhật ký chạy.
6. Mã Synthetic MVP, `synthetic_demo_metrics.json` và `prepared_synthetic_cohort.csv`, kèm nhãn rõ đây là đầu ra synthetic-only, không phải bằng chứng trên bệnh nhân.

Trước khi nộp, mở bản Word trong Microsoft Word, cập nhật mục lục/số trang nếu có, kiểm tra hình thức theo mẫu chính thức của Khoa và lưu lại.

**Rà soát mục lục ngày 30/12:** Theo xác nhận của người dùng, mục lục đã được cập nhật, trang cuối đã được kiểm tra và DOCX đã lưu. Bản lưu được kiểm tra sau đó có tiêu đề “MỤC LỤC”, trường TOC tự động và metadata 119 trang. Chưa đối chiếu độc lập với mẫu định dạng chính thức của Khoa.

## MVP kỹ thuật synthetic

- `src/demo/synthetic_mvp.py` là demo kỹ thuật dùng chuỗi dấu hiệu sinh tồn synthetic có thể tái lập.
- Dùng 24 giờ quan sát để dự báo `synthetic_event_6h` trong horizon mô phỏng 6 giờ; nhãn được sinh từ latent risk, không phải outcome lâm sàng và dữ liệu không hiệu chỉnh theo Challenge 2012/MIMIC-IV.
- So sánh 3 cấu hình trên cùng stratified subject-level holdout (800 đối tượng; 600 train/200 test):

| Cấu hình synthetic | Accuracy | ROC-AUC | Average Precision | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| Logistic Regression – current-value | 0.785 | 0.723 | 0.557 | 0.643 | 0.353 | 0.456 |
| Logistic Regression – temporal features | 0.775 | 0.724 | 0.558 | 0.600 | 0.353 | 0.444 |
| Random Forest – temporal features | 0.730 | 0.735 | 0.566 | 0.477 | 0.608 | 0.534 |

- Synthetic holdout gồm 200 đối tượng (51 dương, 149 âm); cohort gồm 205 nhãn dương và 595 nhãn âm.
- Kết quả JSON: `reports/synthetic_mvp/synthetic_demo_metrics.json`; có thêm Accuracy, Precision và Recall cho từng cấu hình. Các số chỉ phản ánh cơ chế mô phỏng, không ước lượng hiệu năng lâm sàng.
- Bảng synthetic đã chuẩn bị: `reports/synthetic_mvp/prepared_synthetic_cohort.csv` (800 dòng, feature columns, `synthetic_event_6h`, split train/holdout); không chứa bản ghi Challenge 2012 hoặc dữ liệu bệnh nhân.
- Demo không thay thế dữ liệu Challenge 2012 hoặc MIMIC-IV và không làm thay đổi kết luận GATE 1.
- 3 unit test và CLI đã chạy thành công trên Windows/Python 3.12.10 và Python 3.14.5; Linux/macOS chưa kiểm thử.
- Bản Word đã cập nhật nội dung Synthetic MVP theo ba cấu hình tại mục 3.1.9 và phân biệt kiểm thử synthetic với kết quả trên bệnh nhân tại các mục liên quan; không dùng metric mô phỏng để kết luận lâm sàng.
- Mục 3.2.1 làm rõ MIMIC-IV vẫn đang chờ phê duyệt và chưa có kết quả thực nghiệm trên bệnh nhân. Mục 3.5.4 đã thay câu phủ định việc kiểm thử bằng trạng thái chính xác: Synthetic MVP đã kiểm tra kỹ thuật, nhưng chưa có hệ thống được kiểm chứng trên dữ liệu bệnh nhân.
- DOCX đã được kiểm tra tính toàn vẹn ZIP/XML và xác nhận trường mục lục tự động còn tồn tại. Cần mở lại trong Word để rà soát bố cục/phân trang sau cập nhật trước khi nộp.
