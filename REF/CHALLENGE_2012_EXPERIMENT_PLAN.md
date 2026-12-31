# KẾ HOẠCH THỰC NGHIỆM – PHYSIONET/CINC CHALLENGE 2012

> **Phiên bản:** 1.0  
> **Ngày lập:** 28/12/2026  
> **Deadline báo cáo hiện tại:** 31/12/2026
> **Trạng thái tổng thể:** `BLOCKED_BY_GATE_1`  
> **Dataset giai đoạn 1:** PhysioNet/Computing in Cardiology Challenge 2012  
> **Dataset dự kiến giai đoạn 2:** MIMIC-IV (quyền truy cập đang chờ phê duyệt; định hướng thực nghiệm tương lai)
> **Cập nhật:** 31/12/2026 – Dataset Audit Challenge 2012 hoàn tất nhưng GATE 1 không đạt. Synthetic MVP đã chạy ba cấu hình trên 800 đối tượng mô phỏng; báo cáo đã chốt kết quả kỹ thuật và ranh giới kết luận. Giai đoạn kiểm chứng lâm sàng vẫn bị chặn bởi GATE 1 và quyền MIMIC-IV đang chờ phê duyệt.

---

## 1. Có thể giao kế hoạch này cho Agent chạy ngay không?

**Có thể giao cho Agent bắt đầu ngay**, nhưng không nên yêu cầu Agent chạy toàn bộ pipeline huấn luyện ngay từ đầu. Kế hoạch có một cổng kiểm tra bắt buộc:

1. Tải và kiểm tra dữ liệu Challenge 2012.
2. Audit biến `MechVent` và xác minh có thể xác định thời điểm bắt đầu thở máy mới hay không.
3. Chỉ khi nhãn sự kiện hợp lệ và số lượng mẫu đủ dùng mới tạo tập dữ liệu dự báo.
4. Sau đó mới huấn luyện, đánh giá, giải thích và đánh giá cảnh báo.

Nếu `MechVent` không đủ thông tin để xác định thời điểm khởi phát, Agent phải **dừng nhánh dự báo biến cố**, ghi nhận bằng chứng và báo cáo lại. Không được tự suy diễn nhãn từ giá trị thiếu, từ trạng thái thở máy tại một thời điểm đơn lẻ, hoặc tự thay bằng nhãn tử vong.

### Chỉ dẫn bắt buộc cho Agent

- Thực hiện tuần tự từng giai đoạn; không bỏ qua Dataset Audit.
- Không tự thay đổi mục tiêu nghiên cứu, tên đề tài hoặc RQ1–RQ4.
- Không tự đổi Outcome sang tử vong nội viện.
- Không gộp `MechVent` và `In-hospital death` thành một nhãn tổng hợp.
- Không khẳng định Challenge 2012 đánh giá đầy đủ Outcome tổng hợp của nghiên cứu.
- Không tạo số liệu, kết quả, biểu đồ hoặc nhận xét thực nghiệm giả.
- Mọi kết quả phải được sinh từ dữ liệu thực tế và có thể tái lập.
- Lưu script, cấu hình, log, bảng kết quả và hình vào thư mục dự án.
- Sau mỗi giai đoạn, cập nhật mục **Nhật ký tiến độ** ở cuối file này.
- Nếu gặp vấn đề không thể giải quyết hoặc cần quyết định phương pháp luận, dừng và hỏi người dùng; không tự đưa ra giả định làm thay đổi nghiên cứu.

---

## 2. Mục tiêu và phạm vi

### 2.1. Mục tiêu nghiên cứu tổng thể

Xây dựng mô hình học máy theo thời gian có khả năng giải thích để phân tích chuỗi dấu hiệu sinh tồn, dự báo nguy cơ diễn biến xấu và hỗ trợ phát hiện sớm các trường hợp cần được nhân viên y tế chú ý trong quá trình theo dõi bệnh nhân.

Luồng hệ thống:

1. Thu thập chuỗi dấu hiệu sinh tồn.
2. Làm sạch, chuẩn hóa và biểu diễn dữ liệu theo thời gian.
3. Dùng mô hình học máy ước lượng nguy cơ.
4. Giải thích các yếu tố đóng góp vào dự báo.
5. Chuyển điểm nguy cơ thành mức cảnh báo theo ngưỡng được lựa chọn.
6. Hiển thị thông tin và cảnh báo để hỗ trợ nhân viên y tế đánh giá.

Hệ thống là công cụ hỗ trợ, không tự chẩn đoán, chỉ định điều trị hoặc thay thế quyết định chuyên môn.

### 2.2. Vai trò của hai dataset

| Giai đoạn | Dataset | Vai trò |
|---|---|---|
| Giai đoạn 1 | PhysioNet/CinC Challenge 2012 | Thực nghiệm tạm thời, kiểm tra pipeline và đánh giá một biến cố có thể quan sát được nếu dữ liệu đáp ứng điều kiện |
| Giai đoạn 2 | MIMIC-IV | Dataset dự kiến cho thực nghiệm theo Outcome biến cố lâm sàng tổng hợp của nghiên cứu |

Challenge 2012 không phải dataset thay thế tương đương MIMIC-IV. Kết quả của hai dataset phải trình bày tách biệt. Challenge 2012 có nguồn gốc từ MIMIC-II; không được mô tả đây là một nguồn dữ liệu độc lập với toàn bộ hệ sinh thái MIMIC.

### 2.3. Outcome

**Outcome mục tiêu của nghiên cứu:** biến cố lâm sàng tổng hợp, được định nghĩa và kiểm chứng trên dataset chính MIMIC-IV. Các ứng viên có thể gồm khởi phát hỗ trợ hô hấp xâm lấn, khởi phát thuốc vận mạch và biến cố lâm sàng nghiêm trọng khác có định nghĩa, timestamp đáng tin cậy.

**Outcome tạm thời trên Challenge 2012:** khởi phát thở máy cơ học mới, chỉ được sử dụng nếu Dataset Audit xác nhận biến `MechVent` đủ khả năng xác định trạng thái và thời điểm chuyển sang thở máy.

Không được gọi Outcome tạm thời này là Outcome tổng hợp. Không được gộp `MechVent` với `In-hospital death` để tạo nhãn composite.

---

## 3. Cấu hình thực nghiệm dự kiến trên Challenge 2012

Các thông số dưới đây là **cấu hình khởi đầu cần xác minh**, không phải kết luận rằng dữ liệu chắc chắn đáp ứng.

| Thành phần | Cấu hình dự kiến |
|---|---|
| Dataset | PhysioNet/CinC Challenge 2012 |
| Tập có nhãn | Set A và file Outcomes tương ứng |
| Đơn vị phân tích | Một lượt ICU, định danh bằng `RecordID` |
| Dấu hiệu sinh tồn | HR, RespRate, SysABP, DiasABP, MAP, SaO2, Temp |
| Observation Window | 24 giờ |
| Prediction Horizon | 6 giờ |
| Tần suất biểu diễn | Tổng hợp theo giờ |
| Outcome tạm thời | Khởi phát thở máy mới qua `MechVent`, nếu hợp lệ |
| Biểu diễn | Current-value, Temporal-feature, Sequence |
| Mô hình ưu tiên | Logistic Regression, Random Forest, XGBoost |
| Mô hình chuỗi thời gian | GRU; LSTM chỉ triển khai nếu còn đủ thời gian |
| Giải thích | SHAP cho mô hình tương thích |
| Chỉ số phân loại | PR-AUC, ROC-AUC, Recall, Precision, F1, Confusion Matrix |
| Chỉ số cảnh báo | Event Recall, False Alerts, Detection Lead Time nếu timestamp đủ tin cậy |

### Lưu ý về dữ liệu và cửa sổ thời gian

Challenge 2012 cung cấp dữ liệu trong 48 giờ đầu của lượt ICU. Với Observation Window 24 giờ và Prediction Horizon 6 giờ, mỗi Index Time phải có đủ dữ liệu quan sát trước đó và đủ khả năng xác định Outcome trong 6 giờ tiếp theo. Không tự động xem các khoảng không có bản ghi là không xảy ra biến cố.

Cần xác minh ý nghĩa mã hóa của `MechVent` từ tài liệu chính thức và dữ liệu thực tế trước khi diễn giải. Không được mặc định rằng mọi giá trị thiếu hoặc không có dòng dữ liệu tương ứng đều có nghĩa là `MechVent = 0`.

---

## 4. Cấu trúc thư mục và quản lý đầu ra

Agent có thể điều chỉnh đường dẫn theo cấu trúc dự án hiện tại, nhưng cần giữ nguyên ý nghĩa thư mục:

```text
project/
├── data/
│   ├── raw/
│   │   └── challenge-2012/
│   ├── interim/
│   └── processed/
├── configs/
│   └── challenge2012_config.yaml
├── notebooks/
│   ├── 01_dataset_audit.ipynb
│   ├── 02_preprocessing.ipynb
│   ├── 03_model_training.ipynb
│   └── 04_evaluation_explainability.ipynb
├── src/
│   ├── data/
│   ├── features/
│   ├── labels/
│   ├── models/
│   ├── evaluation/
│   └── visualization/
├── reports/
│   ├── dataset_audit/
│   ├── experiments/
│   └── figures/
├── models/
├── logs/
└── docs/
    └── CHALLENGE_2012_EXPERIMENT_PLAN.md
```

Quy tắc:

- Không sửa trực tiếp dữ liệu raw.
- Ghi lại phiên bản thư viện, cấu hình, random seed và thời điểm chạy.
- Lưu danh sách `RecordID` của từng split để tái lập.
- Lưu kết quả test riêng; không dùng test set để chọn mô hình hoặc threshold.
- Không đưa dữ liệu nhạy cảm hoặc thông tin định danh cá nhân vào log/báo cáo.
- Không commit dataset nếu giấy phép hoặc quy định dự án không cho phép.

---

## 5. Kế hoạch triển khai theo giai đoạn

## Giai đoạn 0 – Kiểm tra môi trường

**Trạng thái:** `COMPLETED`

- [x] Xác định thư mục gốc dự án.
- [x] Kiểm tra Python và môi trường ảo.
- [x] Kiểm tra dung lượng ổ đĩa còn trống.
- [x] Kiểm tra các thư viện cần thiết.
- [x] Tạo cấu trúc thư mục đầu ra.
- [x] Ghi lại phiên bản Python, OS và thư viện.

**Đầu ra cần có:**
- `environment.txt` hoặc `requirements.txt`.
- Log kiểm tra môi trường.
- Cấu trúc thư mục dự án.
- `README.md` và script tải/audit để clone lại có thể tái lập.

**Điều kiện hoàn thành:** Có thể chạy script Python và đọc/ghi dữ liệu trong thư mục dự án.

## Giai đoạn 1 – Tải dữ liệu và Dataset Audit

**Trạng thái:** `COMPLETED_WITH_GATE_1_NOT_MET`

Nguồn chính thức: https://physionet.org/content/challenge-2012/1.0.0/

- [x] Đọc điều khoản và xác nhận trang dataset được công khai.
- [x] Tải dữ liệu Challenge 2012 từ nguồn chính thức.
- [x] Xác minh file tải xuống và giải nén.
- [x] Xác định chính xác Set A và file Outcomes tương ứng.
- [ ] Đọc tài liệu mô tả các biến và mã giá trị.
- [x] Thống kê số `RecordID`.
- [x] Thống kê số lượng bản ghi theo từng biến.
- [x] Kiểm tra timestamp, đơn vị đo, giá trị thiếu và giá trị bất thường.
- [x] Thống kê mức độ đầy đủ của HR, RespRate, SysABP, DiasABP, MAP, SaO2 và Temp.
- [x] Audit riêng `MechVent`: giá trị hợp lệ, giá trị thiếu, tần suất, thứ tự thời gian và chuyển trạng thái.
- [x] Xác định số lượt ICU có thể quan sát được chuyển trạng thái từ chưa thở máy sang thở máy.
- [x] Kiểm tra các chuyển trạng thái có xác định được thời điểm đủ tin cậy không.
- [x] Kiểm tra có đủ 24 giờ quan sát trước Index Time và 6 giờ dự báo hay không.
- [x] Thống kê số mẫu dương, âm và không xác định.
- [x] Xuất báo cáo Dataset Audit.

**Đầu ra cần có:**
- `reports/dataset_audit/dataset_overview.csv`
- `reports/dataset_audit/missingness.csv`
- `reports/dataset_audit/mechvent_audit.csv`
- `reports/dataset_audit/dataset_audit.md`
- Hình thống kê chỉ khi được tạo từ dữ liệu thực.

### Cổng quyết định GATE 1

Chỉ tiếp tục tạo nhãn và huấn luyện nếu tất cả điều kiện sau được thỏa mãn:

1. Ý nghĩa và mã hóa `MechVent` được xác minh từ tài liệu đáng tin cậy.
2. Có thể xác định chuyển trạng thái sang thở máy mới với timestamp đủ tin cậy.
3. Có đủ mẫu có cửa sổ quan sát và dự báo hợp lệ.
4. Số lượng mẫu dương không quá ít đến mức không thể đánh giá có ý nghĩa.
5. Quy tắc xác định nhãn không dựa trên suy đoán từ missing values.

Nếu không đạt GATE 1:
- Dừng nhánh dự báo sự kiện thở máy.
- Không tự thay nhãn bằng tử vong nội viện.
- Không tạo nhãn composite giả.
- Báo cáo rõ những điều kiện không đạt và bằng chứng thống kê.
- Chỉ tiếp tục các thử nghiệm kỹ thuật tiền xử lý/biểu diễn dữ liệu nếu chúng vẫn có giá trị, đồng thời ghi rõ không phải đánh giá dự báo biến cố.
- Có thể chạy một MVP riêng bằng dữ liệu synthetic để kiểm tra luồng phần mềm; target và đầu ra phải được ghi rõ là mô phỏng, không dùng làm metric hoặc bằng chứng lâm sàng, và không thay đổi trạng thái GATE 1.

## Giai đoạn 2 – Xây dựng nhãn và tiền xử lý

**Trạng thái:** `BLOCKED_BY_GATE_1`

Chỉ thực hiện sau khi GATE 1 đạt.

- [ ] Chốt định nghĩa Index Time.
- [ ] Xác định quy tắc loại lượt ICU đã thở máy trước Index Time.
- [ ] Xác định quy tắc xử lý trạng thái `MechVent` không rõ.
- [ ] Tạo nhãn 1 nếu khởi phát thở máy mới trong Prediction Horizon.
- [ ] Tạo nhãn 0 nếu đủ thông tin theo dõi và không xảy ra sự kiện trong Prediction Horizon.
- [ ] Loại hoặc đánh dấu không xác định các trường hợp không đủ thông tin theo quy tắc đã định trước.
- [ ] Chuẩn hóa timestamp và đơn vị.
- [ ] Tổng hợp các chỉ số theo giờ.
- [ ] Xử lý missing values; chỉ fit tham số imputation trên train set.
- [ ] Xử lý outliers theo quy tắc được ghi lại.
- [ ] Tạo Current-value representation.
- [ ] Tạo Temporal-feature representation (rolling statistics, delta, slope, missingness).
- [ ] Tạo Sequence representation.
- [ ] Kiểm tra leakage và phân phối nhãn.
- [ ] Lưu tập dữ liệu đã xử lý và metadata.

**Lưu ý chống leakage:**
- Chỉ sử dụng thông tin có sẵn tại hoặc trước Index Time.
- Không sử dụng biến hoặc bản ghi được tạo sau Index Time làm feature.
- Không dùng thông tin trong Prediction Horizon làm đầu vào.
- Imputation, scaling, feature selection và tuning chỉ được fit trên train hoặc validation theo quy trình phù hợp; tuyệt đối không fit trên test.
- Sinh cửa sổ sau khi đã chia `RecordID` vào các split để tránh cùng lượt ICU xuất hiện ở nhiều tập.

### Nhánh kiểm thử kỹ thuật synthetic (không thay thế Giai đoạn 2 trên dữ liệu lâm sàng)

- **Trạng thái nhánh synthetic:** `COMPLETED_FOR_TECHNICAL_DEMO`
- [x] Sinh nhãn synthetic `synthetic_event_6h` theo horizon mô phỏng; nhãn tách khỏi bảng quan sát và không phải outcome bệnh nhân.
- [x] Tạo dữ liệu quan sát 24 giờ; xây dựng current-value và temporal features (mean, standard deviation, slope).
- [x] Chia holdout theo đối tượng trước khi fit model; giữ các giá trị scaling bên trong pipeline Logistic Regression để fit trên train.
- [x] Xuất bảng feature/label/split tái lập tại `reports/synthetic_mvp/prepared_synthetic_cohort.csv`.
- [ ] Kiểm chứng Index Time, censoring, MechVent missingness, đơn vị lâm sàng, outlier, imputation và sequence representation trên dữ liệu thật.

> Nhánh synthetic chỉ chứng minh các bước phần mềm có thể chạy với nhãn/feature giả lập. Không đánh dấu các checklist lâm sàng phía trên là hoàn thành; Giai đoạn 2 của Challenge 2012 vẫn `BLOCKED_BY_GATE_1`.

## Giai đoạn 3 – Chia dữ liệu và huấn luyện mô hình

**Trạng thái:** `BLOCKED_BY_GIAI_DOAN_2`

Nhánh so sánh mô hình synthetic (LR current-value, LR temporal features, RF temporal features) đã chạy để kiểm thử kỹ thuật; không hoàn thành hoặc thay thế Giai đoạn 3 trên dữ liệu bệnh nhân.

- [ ] Chia train/validation/test theo `RecordID`.
- [ ] Tỷ lệ khởi đầu 70/15/15 nếu số lượng mẫu cho phép.
- [ ] Dùng stratification nếu khả thi và ghi lại trường hợp không thể stratify.
- [ ] Lưu danh sách RecordID của từng split.
- [ ] Huấn luyện Logistic Regression.
- [ ] Huấn luyện Random Forest.
- [ ] Huấn luyện XGBoost.
- [ ] Chọn mô hình tốt nhất trên validation theo tiêu chí đã xác định, ưu tiên PR-AUC.
- [ ] Xử lý mất cân bằng chỉ trên train set.
- [ ] Tối ưu tham số bằng train/validation.
- [ ] Chọn threshold trên validation.
- [ ] Đánh giá cuối cùng một lần trên test.
- [ ] Lưu model, preprocessing pipeline, config và log.

GRU là phần mở rộng sau khi có baseline đáng tin cậy. LSTM không bắt buộc nếu thời gian hoặc tài nguyên hạn chế.

## Giai đoạn 4 – Đánh giá mô hình

**Trạng thái:** `BLOCKED_BY_GIAI_DOAN_3`

- [ ] Tính PR-AUC.
- [ ] Tính ROC-AUC.
- [ ] Tính Recall, Precision và F1.
- [ ] Tạo Confusion Matrix.
- [ ] Báo cáo kết quả trên validation và test tách biệt.
- [ ] So sánh Current-value, Temporal-feature và Sequence.
- [ ] So sánh LR, RF và XGBoost.
- [ ] Báo cáo số lượng mẫu và tỷ lệ nhãn đi kèm từng kết quả.
- [ ] Ghi nhận độ bất định hoặc khoảng tin cậy nếu triển khai được phù hợp.

Không tuyên bố mô hình tốt nhất nếu chưa có kết quả test. Không chọn threshold dựa trên test set.

## Giai đoạn 5 – Giải thích mô hình và đánh giá cảnh báo

**Trạng thái:** `BLOCKED_BY_GIAI_DOAN_4`

- [ ] Chạy SHAP cho mô hình phù hợp.
- [ ] Tạo biểu đồ SHAP global từ dữ liệu thực.
- [ ] Phân tích một số trường hợp dự báo cụ thể.
- [ ] Diễn giải feature contribution là mức đóng góp vào dự báo, không phải quan hệ nhân quả.
- [ ] Xây dựng quy tắc gom các cảnh báo liên tiếp thành alert episode.
- [ ] Xác định quy tắc ghép alert episode với sự kiện.
- [ ] Tính Event Recall nếu định nghĩa sự kiện và timestamp đủ tin cậy.
- [ ] Tính False Alerts theo lượt ICU hoặc theo thời gian theo dõi.
- [ ] Tính Detection Lead Time chỉ khi timestamp khởi phát sự kiện đủ chính xác.
- [ ] Phân tích đánh đổi giữa Recall và gánh nặng cảnh báo.
- [ ] Ghi rõ ngưỡng được chọn trên validation, không tối ưu trên test.

Nếu không thể xác định timestamp sự kiện đáng tin cậy, không báo cáo Detection Lead Time như một chỉ số đã được đo lường.

## Giai đoạn 6 – Hoàn thiện báo cáo

**Trạng thái:** `COMPLETED_WITH_LIMITATIONS`

- [x] Cập nhật mục 2.1: dataset hai giai đoạn và Outcome riêng cho Challenge 2012.
- [x] Cập nhật mục 2.2: quy tắc xử lý `MechVent`, timestamp và missingness.
- [x] Giữ mục 2.3: Current-value, Temporal-feature, Sequence và đánh dấu chưa tạo trên Challenge 2012.
- [x] Cập nhật mục 2.4: mô hình dự kiến và ghi rõ chưa huấn luyện do GATE 1.
- [x] Cập nhật mục 2.5: chia theo RecordID, kiểm soát leakage; ghi rõ chưa thực hiện split huấn luyện.
- [x] Giữ mục 2.6: SHAP, nhưng chỉ điền kết quả khi đã chạy.
- [x] Cập nhật mục 2.7: ghi rõ không có đánh giá cảnh báo nếu thiếu nhãn/timestamp.
- [x] Cập nhật mục 2.8: quy trình tổng thể và điểm dừng theo GATE 1.
- [x] Cập nhật mục 3.1: trạng thái dataset, pipeline và thực nghiệm thực tế.
- [x] Điền trạng thái không có kết quả mô hình thực tế vào mục 3.2.
- [x] Ghi rõ không có biểu đồ SHAP thực tế trong mục 3.3.
- [x] Ghi rõ không có chỉ số cảnh báo đã tính được trong mục 3.4.
- [x] Thảo luận giới hạn của Challenge 2012 trong mục 3.5.
- [x] Ghi rõ MIMIC-IV đang chờ quyền truy cập và là dataset nghiên cứu chính.
- [x] Không viết kết luận vượt quá bằng chứng thực nghiệm.
- [x] Kiểm tra tính nhất quán giữa tên đề tài, RQ1–RQ4, Outcome và kết luận.

**Giới hạn còn lại trước khi nộp:** kiểm tra định dạng cuối cùng theo mẫu của Khoa; thực nghiệm MIMIC-IV và trả lời RQ1–RQ4 bị phụ thuộc vào quyền truy cập và Dataset Audit trên bộ dữ liệu chính.

---

## 6. Tiêu chí nghiệm thu tối thiểu trước deadline

Ưu tiên hoàn thành theo thứ tự:

### Mức bắt buộc
- [ ] Dataset Audit có thể tái lập.
- [ ] Có kết luận đạt/không đạt về khả năng tạo nhãn thở máy mới.
- [ ] Nếu đạt GATE 1: có tập dữ liệu train/validation/test không leakage.
- [ ] Có ít nhất một baseline LR được huấn luyện và đánh giá đúng quy trình.
- [ ] Có ít nhất một mô hình cây (RF hoặc XGBoost) nếu thời gian cho phép.
- [ ] Có các metric thực tế và mô tả giới hạn.
- [ ] Báo cáo phân biệt rõ kết quả Challenge 2012 với kế hoạch MIMIC-IV.

### Mức mở rộng nếu còn thời gian
- [ ] So sánh đầy đủ LR, RF và XGBoost.
- [ ] GRU.
- [ ] SHAP global/local.
- [ ] Event Recall, False Alerts và Detection Lead Time.
- [ ] Hình minh họa giao diện/prototype, ghi rõ là thiết kế minh họa nếu chưa tích hợp mô hình chạy thật.

**Không đánh đổi tính trung thực khoa học để hoàn thành checklist.** Nếu GATE 1 không đạt, kết quả audit trung thực vẫn là một kết quả có giá trị; phải mô tả đúng rằng thực nghiệm dự báo sự kiện chưa thể tiến hành trên dataset này.

---

## 7. Quy tắc cập nhật tiến độ sau mỗi lần Agent làm việc

Sau mỗi lần chạy hoặc hoàn thành một tác vụ, Agent phải cập nhật:

1. Trạng thái tổng thể.
2. Checklist của giai đoạn vừa thực hiện.
3. Ngày/giờ thực hiện.
4. Lệnh hoặc script đã chạy.
5. File đầu ra đã tạo.
6. Số liệu quan trọng được sinh ra từ dữ liệu thực.
7. Lỗi hoặc giới hạn gặp phải.
8. Quyết định tiếp theo và lý do.

Không xóa lịch sử cập nhật cũ. Nếu thay đổi phương pháp, ghi vào nhật ký và nêu lý do; không âm thầm sửa định nghĩa nhãn hoặc cấu hình đã dùng.

### Trạng thái chuẩn

- `NOT_STARTED`: chưa bắt đầu.
- `IN_PROGRESS`: đang thực hiện.
- `BLOCKED`: bị chặn bởi điều kiện hoặc lỗi.
- `BLOCKED_BY_GATE_1`: chưa đạt điều kiện tạo nhãn.
- `COMPLETED`: hoàn thành và có đầu ra kiểm chứng.
- `NOT_APPLICABLE`: không áp dụng, phải ghi lý do.

---

## 8. Nhật ký tiến độ

> Agent: thêm bản ghi mới lên đầu danh sách mỗi khi cập nhật. Không ghi số liệu nếu chưa có file đầu ra xác minh.

### Log 001 – Hoàn tất Giai đoạn 0 và Dataset Audit

- **Ngày:** 29/12/2026
- **Trạng thái:** `BLOCKED_BY_GATE_1`
- **Lệnh:** `python src\data\dataset_audit.py`
- **Đầu ra:** `reports/dataset_audit/dataset_audit.md`, `dataset_overview.csv`, `missingness.csv`, `missingness_summary.csv`, `mechvent_audit.csv`, `dataset_errors.csv`
- **Số liệu:** 4000 RecordID; 3989 lượt có ít nhất 24 giờ; 76 lượt có ít nhất 48 giờ; 2529 lượt có ít nhất một quan sát `MechVent=1`; 0 chuyển trạng thái quan sát được `0 -> 1`; 0 chuyển trạng thái quan sát được `1 -> 0`; 0 lỗi phân tích file.
- **Hạn chế:** Không xác minh được mã hóa chính thức và timestamp đủ tin cậy để định nghĩa khởi phát thở máy mới. Các dòng thiếu `MechVent` không được chuyển thành giá trị 0.
- **Quyết định:** Dừng nhánh dự báo khởi phát thở máy, không thay Outcome bằng tử vong trong viện và không tạo nhãn composite. Tiếp theo chỉ có thể thực hiện kỹ thuật tiền xử lý/biểu diễn nếu vẫn có giá trị, với ghi chú rõ không phải đánh giá dự báo biến cố, hoặc chờ thêm bằng chứng mã hóa dữ liệu.

### Log 002 – Hoàn thiện bản nộp nhanh

- **Ngày:** 29/12/2026
- **Trạng thái trước:** `BLOCKED_BY_GATE_1`
- **Trạng thái sau:** `BLOCKED_BY_GATE_1`
- **Tác vụ đã thực hiện:** Cập nhật bản thảo báo cáo, tạo trạng thái nộp nhanh, bổ sung hash tài liệu chính thức vào Dataset Audit và chạy lại audit.
- **Script/lệnh đã chạy:** `python src\data\dataset_audit.py`
- **File đầu ra:** `reports/dataset_audit/dataset_audit.md`, `reports/dataset_audit/dataset_overview.csv`, `reports/dataset_audit/missingness.csv`, `reports/dataset_audit/missingness_summary.csv`, `reports/dataset_audit/mechvent_audit.csv`, `reports/SUBMISSION_STATUS_31_12_2026.md`
- **Quyết định:** Không huấn luyện mô hình thay Outcome. Giữ MIMIC-IV làm dataset chính và tiếp tục sau Credentialing.
- **Bước tiếp theo:** Kiểm tra lại báo cáo trước nộp, bám sát hạn 31/12/2026.

### Log 003 – Bổ sung luồng clone và tái lập dữ liệu

- **Ngày:** 29/12/2026
- **Trạng thái trước:** `BLOCKED_BY_GATE_1`
- **Trạng thái sau:** `BLOCKED_BY_GATE_1`
- **Tác vụ đã thực hiện:** Thêm README, script tải Set A, kiểm tra SHA-256, script setup Windows và kiểm tra syntax Python.
- **Script/lệnh đã chạy:** `python src\data\download_challenge2012.py`; `python src\data\dataset_audit.py`; `python -m compileall -q src`
- **File đầu ra:** `README.md`, `setup.ps1`, `src/data/download_challenge2012.py`, báo cáo Dataset Audit cập nhật.
- **Kết quả thực tế:** Download được 4000 file Set A; SHA-256 khớp; 3989 RecordID có ít nhất 24 giờ; 0 chuyển trạng thái MechVent 0 -> 1.
- **Quyết định:** Clone mới có thể tự tải dữ liệu và chạy audit; không thay đổi GATE 1 hoặc Outcome.

### Log 004 – Hoàn thiện phương pháp và thảo luận

- **Ngày:** 29/12/2026
- **Trạng thái trước:** `BLOCKED_BY_GATE_1`
- **Trạng thái sau:** `BLOCKED_BY_GATE_1`
- **Tác vụ đã thực hiện:** Làm rõ xử lý timestamp/missingness, trạng thái các mô hình và metric chưa chạy, quy trình dừng tại GATE 1, hạn chế dataset và kết luận/hướng phát triển.
- **File đầu ra:** `REF/Ban_thao_bao_cao_TTTN_MIMIC_IV_v0_1.md`
- **Kết quả thực tế:** Không bổ sung số liệu hoặc kết luận ngoài các kết quả Dataset Audit đã xác minh.
- **Giới hạn:** MIMIC-IV vẫn đang chờ quyền truy cập; RQ1–RQ4 chưa được trả lời bằng thực nghiệm.
- **Bước tiếp theo:** Soát định dạng theo mẫu nộp chính thức và xác nhận với giảng viên hướng dẫn việc nộp báo cáo khi dataset chính đang chờ Credentialing.

### Log 005 – Tạo bản Word cập nhật

- **Ngày:** 29/12/2026
- **Trạng thái trước:** `BLOCKED_BY_GATE_1`
- **Trạng thái sau:** `BLOCKED_BY_GATE_1`
- **Tác vụ đã thực hiện:** Tạo bản Word riêng từ báo cáo đã định dạng sẵn ngày 20/12; bổ sung kết quả audit Challenge 2012, trạng thái GATE 1, môi trường audit và kết luận cập nhật. Giữ nguyên tài liệu nguồn.
- **File đầu ra:** `reports/Bao_cao_TTTN_MIMIC_IV_cap_nhat_31_12_2026.docx`
- **Giới hạn:** Cần mở trong Word để kiểm tra phân trang và cập nhật mục lục/số trang nếu tài liệu có trường tương ứng.
- **Bước tiếp theo:** Kiểm tra trực quan bản Word, đối chiếu mẫu chính thức và xác nhận với giảng viên hướng dẫn.

### Log 012 – Bổ sung công khai MVP synthetic vào báo cáo

- **Ngày:** 30/12/2026
- **Trạng thái trước:** `BLOCKED_BY_GATE_1`
- **Trạng thái sau:** `BLOCKED_BY_GATE_1`
- **Tác vụ đã thực hiện:** Người dùng bổ sung đoạn minh bạch về Synthetic MVP vào bản Word, trong mục 3.1.9 “Trạng thái triển khai thực nghiệm”.
- **Kết quả thực tế:** Đoạn nêu rõ 400 đối tượng giả lập, cửa sổ 24 giờ, split 300/100, baseline Logistic Regression, 100 dự đoán synthetic và không tính metric lâm sàng. Đã xác nhận nội dung có trong DOCX đã lưu và nằm trước mục 3.1.10.
- **Quyết định:** Giữ nguyên DOCX do người dùng chỉnh sửa; GATE 1 vẫn không đạt và Synthetic MVP không được xem là kết quả thực nghiệm trên bệnh nhân.
- **Bước tiếp theo:** Tạo mốc Git cho bản Word đã cập nhật; giữ mọi kết quả synthetic được gắn nhãn kiểm thử phần mềm.

### Log 013 – Đồng bộ trạng thái kế hoạch trước khi nộp

- **Ngày:** 30/12/2026
- **Trạng thái tổng thể:** `BLOCKED_BY_GATE_1`
- **Tác vụ đã thực hiện:** Rà soát trạng thái dataset, MVP, dependency và mốc nộp giữa kế hoạch với checklist submission.
- **Kết quả:** MIMIC-IV được ghi nhận là không sử dụng được trong phạm vi báo cáo hiện tại; Synthetic MVP được ghi rõ là kiểm thử kỹ thuật; deadline kế hoạch được đồng bộ về 31/12/2026.
- **Giới hạn:** Chưa có outcome lâm sàng hợp lệ để huấn luyện/đánh giá trên Challenge 2012; không có metric nghiên cứu.
- **Bước tiếp theo:** Người dùng đối chiếu lần cuối với mẫu Khoa và nộp báo cáo; không chạy thêm thực nghiệm dự báo nếu chưa có nhãn/dữ liệu hợp lệ.

### Log 014 – Tính metric cho Synthetic MVP

- **Ngày:** 30/12/2026
- **Trạng thái tổng thể:** `BLOCKED_BY_GATE_1`
- **Tác vụ đã thực hiện:** Mở rộng demo để tính metric trên synthetic holdout và xuất JSON có nhãn `synthetic_only`.
- **Kết quả mô phỏng:** 400 đối tượng synthetic, 24 giờ/đối tượng; split theo đối tượng 300/100; Logistic Regression; accuracy 0.730, ROC-AUC 0.798, Average Precision 0.812, precision 0.727, recall 0.769, F1 0.748.
- **Đầu ra:** `reports/synthetic_mvp/synthetic_demo_metrics.json`.
- **Giới hạn/diễn giải:** Phân phối và xu hướng được quy định minh họa trong code, không hiệu chỉnh theo Challenge 2012/MIMIC-IV; target sinh ngẫu nhiên từ latent synthetic risk. Các metric chỉ phản ánh cơ chế mô phỏng và không chứng minh hiệu năng trên bệnh nhân. Không thay đổi kết luận GATE 1.
- **Kiểm chứng:** 3 unit test đạt; CLI chạy trên Windows/Python 3.12 và 3.14, cùng tạo ra kết quả giống nhau.
- **Bước tiếp theo:** Cập nhật nội dung mục 3.1.9 trong DOCX để nói rõ các metric synthetic đã tính; không đưa chúng vào phần kết quả lâm sàng mục 3.2.

### Log 015 – Đồng bộ phần hạn chế với kết quả MVP

- **Ngày:** 31/12/2026
- **Trạng thái tổng thể:** `BLOCKED_BY_GATE_1`
- **Tác vụ đã thực hiện:** Người dùng thay đoạn kiểm chứng thực nghiệm trong mục 3.5.3 để phân biệt MVP synthetic với thực nghiệm trên bệnh nhân.
- **Kết quả kiểm tra:** Đoạn hiện nêu đúng pipeline synthetic, các metric synthetic holdout và giới hạn lâm sàng; nhãn mở đầu không còn lặp; câu cũ khẳng định pipeline chưa triển khai đã được loại bỏ. Mục 3.1.9 vẫn có mô tả synthetic.
- **DOCX:** Đã lưu; metadata Word ghi 119 trang. Trường mục lục tự động còn tồn tại.
- **Quyết định:** Nội dung phần trạng thái thực nghiệm và hạn chế đã nhất quán; synthetic metrics chỉ là kiểm thử minh họa, không thay đổi kết luận GATE 1.
- **Bước tiếp theo:** Commit và đẩy bản DOCX đã rà soát cùng nhật ký cập nhật.

### Log 016 – Mở rộng MVP thành so sánh dự báo synthetic theo thời gian

- **Ngày:** 31/12/2026
- **Trạng thái tổng thể:** `BLOCKED_BY_GATE_1`
- **Tác vụ đã thực hiện:** Thay demo fit/predict đơn lẻ bằng cohort synthetic tái lập: dùng 24 giờ quan sát để dự báo nhãn biến cố synthetic trong horizon 6 giờ; so sánh LR current-value, LR temporal features (mean/std/slope) và Random Forest temporal features.
- **Thiết kế chia dữ liệu:** 800 đối tượng synthetic; stratified holdout theo đối tượng 600 train / 200 test; 205 nhãn dương tổng thể, trong đó 51 dương ở holdout.
- **Kết quả synthetic holdout:** LR current-value ROC-AUC 0.723, AP 0.557, F1 0.456; LR temporal ROC-AUC 0.724, AP 0.558, F1 0.444; RF temporal ROC-AUC 0.735, AP 0.566, F1 0.534.
- **Đầu ra:** `reports/synthetic_mvp/synthetic_demo_metrics.json`.
- **Giới hạn:** Outcome được sinh từ latent synthetic risk; không hiệu chỉnh theo Challenge 2012/MIMIC-IV. Không xem các metric là hiệu năng lâm sàng hoặc kết luận temporal features tốt hơn trên bệnh nhân. GATE 1 vẫn không đạt.
- **Kiểm chứng:** 3 unit test và CLI đạt trên Windows/Python 3.12 và 3.14; cùng seed tạo cùng metric trong hai môi trường.
- **Bước tiếp theo:** Cập nhật phần mô tả synthetic trong DOCX để phản ánh đúng 3 cấu hình và ghi rõ kết quả chỉ thuộc mô phỏng; giữ MIMIC-IV là hướng tương lai đang chờ phê duyệt.

### Log 017 – Xuất dữ liệu đã chuẩn bị cho nhánh synthetic

- **Ngày:** 31/12/2026
- **Trạng thái Giai đoạn 2 lâm sàng:** `BLOCKED_BY_GATE_1`
- **Tác vụ đã thực hiện:** Bổ sung xuất bảng đã chuẩn bị gồm current-value, temporal features, nhãn synthetic 6 giờ và split theo đối tượng.
- **Đầu ra:** `reports/synthetic_mvp/prepared_synthetic_cohort.csv`; 800 hàng, 23 cột; 205 nhãn dương, 595 nhãn âm; 600 train và 200 holdout.
- **Kiểm tra leakage:** Bảng feature không chứa cột outcome; nhãn tách riêng, split gắn ở cấp đối tượng và scaling LR fit trong pipeline trên train.
- **Kiểm chứng:** 3 unit test và CLI xuất dữ liệu/metric thành công trên Windows/Python 3.12 và 3.14.
- **Giới hạn:** Dữ liệu không có missingness, censoring, đơn vị/outlier lâm sàng hoặc sequence tensor; không kiểm chứng các bước đó trên bệnh nhân. Không đánh dấu các checklist Giai đoạn 2 lâm sàng đã hoàn thành.
- **Bước tiếp theo:** Cập nhật báo cáo Word để phản ánh kết quả ba cấu hình mới; giữ GATE 1 và MIMIC-IV status riêng biệt.

### Log 011 – Tạo MVP kỹ thuật bằng dữ liệu synthetic

- **Ngày:** 30/12/2026
- **Trạng thái trước:** `BLOCKED_BY_GATE_1`
- **Trạng thái sau:** `BLOCKED_BY_GATE_1`
- **Tác vụ đã thực hiện:** Thêm generator synthetic tái lập, trích xuất đặc trưng theo bệnh nhân, baseline Logistic Regression và CLI smoke test riêng.
- **Phạm vi dữ liệu:** Chuỗi 24 giờ giả lập trong bộ nhớ; `demo_target` là nhãn synthetic, không phải MechVent, tử vong hoặc outcome lâm sàng.
- **Quy tắc báo cáo:** Chỉ xác nhận pipeline fit/predict; không tính hoặc công bố metric như hiệu năng nghiên cứu.
- **Kiểm chứng:** Virtual environment sạch trên Windows/Python 3.12.10 cài `requirements.txt` (pandas 3.1.2/scikit-learn 1.10.0), 2 unit test đạt và CLI chạy. 2 unit test và CLI cũng đạt trên Python 3.14.5/scikit-learn 1.9.0. Baseline fit trên 300 bệnh nhân synthetic và sinh 100 dự đoán synthetic, không tính metric. Resolver dry-run cho Python 3.10 chọn pandas 2.3.3/scikit-learn 1.7.2.
- **Giới hạn:** Chưa chạy trực tiếp trên Python 3.10 hoặc Linux/macOS. Synthetic demo không xác nhận giả thuyết nghiên cứu hoặc hiệu năng lâm sàng.
- **Bước tiếp theo:** Giữ MVP tách biệt khỏi Dataset Audit Challenge 2012; chỉ đưa vào báo cáo như kiểm thử phần mềm minh họa, không như thực nghiệm mô hình trên bệnh nhân.

### Log 010 – Hoàn tất mục lục và rà soát trang cuối

- **Ngày:** 30/12/2026
- **Trạng thái trước:** `BLOCKED_BY_GATE_1`
- **Trạng thái sau:** `BLOCKED_BY_GATE_1`
- **Tác vụ đã thực hiện:** Theo xác nhận của người dùng, cập nhật mục lục, kiểm tra trang cuối và lưu bản Word. Kiểm tra read-only bản DOCX đã lưu.
- **Kết quả thực tế:** Tiêu đề mục lục là “MỤC LỤC”; trường TOC tự động (`TOC \o "1-3" \h \z \u`) và các trường PAGEREF vẫn còn; metadata Word ghi 118 trang. Người dùng xác nhận đã kiểm tra trang cuối.
- **Lỗi/giới hạn:** Chưa có mẫu định dạng chính thức của Khoa trong workspace để đối chiếu độc lập. Không chỉnh sửa nội dung DOCX trong lần kiểm tra này.
- **Quyết định:** Giữ nguyên nội dung Word đã lưu; giữ trạng thái khoa học `BLOCKED_BY_GATE_1`, không huấn luyện hoặc báo cáo metric trên Challenge 2012.
- **Bước tiếp theo:** Kiểm tra diff, tạo và đẩy mốc Git; tiếp tục theo dõi quyền truy cập MIMIC-IV và chỉ chạy thực nghiệm sau khi có dữ liệu/quyền phù hợp.

### Log 009 – Rà soát mục lục sau khi người dùng hoàn tất

- **Ngày:** 30/12/2026
- **Trạng thái trước:** `BLOCKED_BY_GATE_1`
- **Trạng thái sau:** `BLOCKED_BY_GATE_1`
- **Tác vụ đã thực hiện:** Kiểm tra mục lục trong bản DOCX cập nhật mà không sửa nội dung hoặc lưu đè thay đổi của người dùng.
- **Kết quả thực tế:** DOCX có trường mục lục tự động (`TOC \o "1-3" \h \z \u`) cùng các mục và số trang đã lưu; mục cuối hiển thị trang 117, metadata Word ghi 118 trang. Nội dung kết luận và kiến nghị vẫn có ở cuối tài liệu; XML không có ngắt trang tường minh ở phần kết thúc.
- **Lỗi/giới hạn:** Nút cập nhật mục lục trong Word đang bị vô hiệu hóa; thao tác điều hướng bàn phím bị từ chối do không xác minh được foreground. Không xác nhận được hình thức trực quan, số trang sau khi làm mới, hoặc trang 118 có bị trắng hay không. Tiêu đề mục lục đang hiển thị bằng tiếng Anh; chưa đối chiếu được yêu cầu định dạng chính thức của Khoa.
- **Quyết định:** Giữ nguyên DOCX do người dùng chỉnh sửa; không tự đổi tiêu đề, làm mới trường, hoặc commit khi chưa xác nhận xong hình thức cuối.
- **Bước tiếp theo:** Khi Word sẵn sàng, kiểm tra trang cuối và mẫu của Khoa; nếu Word cho phép thì cập nhật mục lục, kiểm tra lại số trang, lưu bản cuối rồi mới tạo commit nộp.

### Log 007 – Rà soát bố cục Word và yêu cầu mục lục

- **Ngày:** 29/12/2026
- **Trạng thái trước:** `BLOCKED_BY_GATE_1`
- **Trạng thái sau:** `BLOCKED_BY_GATE_1`
- **Tác vụ đã thực hiện:** Mở bản Word cập nhật để kiểm tra trực quan; người dùng đồng ý chèn mục lục tự động.
- **Quan sát:** Word hiển thị 113 trang; hai trang bìa đứng trước Chương 1 ở trang 3. Chưa có mục lục.
- **Kết quả:** Chưa chèn mục lục và chưa lưu thay đổi. Thao tác nhập bị hủy do cửa sổ khác giành focus và UI Automation không đặt được focus; đã dừng để tránh sửa nhầm tài liệu hoặc vượt qua trạng thái người dùng.
- **Bước tiếp theo:** Chỉ thử lại khi cửa sổ Word sẵn sàng; sau khi chèn, cập nhật trường mục lục, rà soát phân trang và lưu bản Word.

### Log 006 – Kiểm chứng môi trường clone trên Python mới

- **Ngày:** 29/12/2026
- **Trạng thái trước:** `BLOCKED_BY_GATE_1`
- **Trạng thái sau:** `BLOCKED_BY_GATE_1`
- **Tác vụ đã thực hiện:** Giảm `requirements.txt` xuống pandas (thư viện ngoài duy nhất được pipeline audit sử dụng), nới phiên bản để pip chọn bản tương thích với Python; ghi rõ phạm vi kiểm chứng trong README và checklist nộp.
- **Lệnh:** Tạo virtual environment Python 3.14 sạch, cài từ `requirements.txt`, sao chép mã audit và dữ liệu vào thư mục tạm, rồi chạy `python src\\data\\dataset_audit.py`.
- **Kết quả:** Python 3.14.5 cài pandas 3.1.2 thành công; audit đọc 4000 RecordID, có 0 lỗi phân tích, 3989 RecordID có ít nhất 24 giờ dữ liệu và 0 chuyển trạng thái `MechVent` `0 -> 1`.
- **Đầu ra:** Báo cáo audit được tạo thành công trong thư mục kiểm thử tạm; thư mục này đã được dọn sau khi kiểm tra.
- **Giới hạn:** Đã kiểm tra chạy thực tế trên Windows với Python 3.12.10/pandas 3.0.6 và Python 3.14.5/pandas 3.1.2. Dependency resolver dry-run cho Python 3.10/Windows chọn pandas 2.3.3 nhưng chưa chạy audit thực tế; Linux/macOS cũng chưa được kiểm thử.
- **Quyết định tiếp theo:** Không tiếp tục huấn luyện trên Challenge 2012 vì GATE 1 không đạt; ưu tiên kiểm tra Word theo mẫu Khoa và hỏi giảng viên về tình trạng quyền MIMIC-IV.

### Log 008 – Kiểm chứng clone GitHub sạch end-to-end

- **Ngày:** 30/12/2026
- **Trạng thái trước:** `BLOCKED_BY_GATE_1`
- **Trạng thái sau:** `BLOCKED_BY_GATE_1`
- **Tác vụ đã thực hiện:** Shallow-clone repository trên GitHub vào thư mục tạm, tạo môi trường ảo mới, cài requirements, tải dữ liệu và chạy `setup.ps1`.
- **Kết quả:** Setup thành công trên Windows/Python 3.12; tải và xác minh checksum Set A, có 4000 file; audit 4000 RecordID, 0 lỗi phân tích, 3989 RecordID có ít nhất 24 giờ dữ liệu, 0 chuyển trạng thái `MechVent` `0 -> 1`.
- **Giới hạn kiểm tra:** Phần kiểm tra phụ sau audit cố đọc `dataset_errors.csv` rỗng như CSV có header nên Python báo `EmptyDataError`; chính lệnh audit đã báo 0 lỗi và sinh báo cáo. Không phải lỗi trong `setup.ps1` hay Dataset Audit.
- **Dọn dẹp:** Thư mục clone/môi trường tạm được xóa sau lần chạy.
- **Bước tiếp theo:** Giữ nguyên thay đổi Word chưa commit do người dùng đang tạo mục lục; sau khi người dùng báo hoàn thành, kiểm tra nội dung/mục lục/phân trang rồi mới lưu mốc cuối.

### Log 000 – Khởi tạo kế hoạch

- **Ngày:** 28/12/2026
- **Trạng thái:** `NOT_STARTED`
- **Nội dung:** Khởi tạo kế hoạch thực nghiệm Challenge 2012 theo hướng Outcome tạm thời là khởi phát thở máy mới, có GATE 1 bắt buộc.
- **Kết quả:** Chưa chạy dữ liệu, chưa có kết quả thực nghiệm.

### Log 018 – Đồng bộ trạng thái MVP trong báo cáo Word

- **Ngày:** 31/12/2026
- **Trạng thái trước:** `BLOCKED_BY_GATE_1`
- **Trạng thái sau:** `BLOCKED_BY_GATE_1`
- **Tác vụ đã thực hiện:** Sửa mục 3.2.1 để giữ trạng thái MIMIC-IV chờ phê duyệt và phân biệt rõ metric synthetic với kết quả trên bệnh nhân; sửa mục 3.5.4 để ghi nhận kiểm thử kỹ thuật Synthetic MVP nhưng không tuyên bố có hệ thống lâm sàng đã kiểm chứng.
- **Kiểm chứng:** Xác nhận đúng hai đoạn thay thế trong DOCX; kiểm tra tính toàn vẹn gói ZIP/XML và sự tồn tại của trường mục lục tự động.
- **Giới hạn:** Chưa kiểm tra hiển thị, phân trang hoặc cập nhật mục lục bằng Word sau khi sửa.
- **Quyết định:** GATE 1 tiếp tục không đạt; MIMIC-IV vẫn chờ phê duyệt; không có kết quả hiệu năng trên bệnh nhân.
- **Bước tiếp theo:** Mở DOCX trong Word để rà soát bố cục cuối cùng trước khi nộp.

### Log 019 – Chốt kết quả MVP và phạm vi báo cáo

- **Ngày:** 31/12/2026
- **Trạng thái trước:** `BLOCKED_BY_GATE_1`
- **Trạng thái sau:** `BLOCKED_BY_GATE_1`
- **Tác vụ đã thực hiện:** Thay bảng kết quả trống bằng kết quả ba cấu hình Synthetic MVP; cập nhật trạng thái các thí nghiệm, SHAP, cảnh báo và nguyên mẫu theo phạm vi thực tế; gỡ hai bảng mẫu kết quả chưa có dữ liệu khỏi phần phương pháp; viết lại kết luận để nêu rõ đầu ra đã hoàn thành và giới hạn lâm sàng.
- **Kết quả:** Báo cáo ghi nhận Dataset Audit 4.000 RecordID, GATE 1 không đạt, Synthetic MVP 800 đối tượng/600-200 holdout và ba cấu hình có metric; các metric được gắn nhãn synthetic-only. Không có metric bệnh nhân, SHAP lâm sàng hoặc alert-level result.
- **Kiểm chứng:** DOCX mở được như gói ZIP/XML hợp lệ; trường mục lục tự động còn tồn tại; các bảng trạng thái/kết quả đã được đọc lại và đối chiếu với metric MVP.
- **Giới hạn:** Chưa kiểm tra trực quan bố cục và phân trang bằng Word sau khi cập nhật.
- **Quyết định:** Báo cáo được chốt trong phạm vi nghiên cứu phương pháp và kiểm thử kỹ thuật synthetic, không mô tả là nghiên cứu đã xác nhận hiệu quả lâm sàng. GATE 1 và trạng thái chờ phê duyệt MIMIC-IV không thay đổi.
- **Bước tiếp theo:** Mở Word rà soát hình thức, cập nhật mục lục/số trang nếu cần; nộp cùng mô tả rõ đây là MVP kỹ thuật, không phải kết quả lâm sàng.

### Log 020 – Đối chiếu nguồn dữ liệu với đầu ra có thể tái lập

- **Ngày:** 31/12/2026
- **Trạng thái trước:** `BLOCKED_BY_GATE_1`
- **Trạng thái sau:** `BLOCKED_BY_GATE_1`
- **Tác vụ đã thực hiện:** Rà soát các mô tả nguồn dữ liệu trong DOCX với mã và đầu ra đang có trong repository; sửa bảng nguồn dữ liệu thành MIMIC-IV (dự kiến, đang chờ phê duyệt), Challenge 2012 (Dataset Audit) và Synthetic MVP (kiểm thử kỹ thuật).
- **Kết quả:** Loại bỏ mô tả cũ khiến người đọc hiểu rằng PhysioNet Challenge 2019 hoặc MIMIC-IV Demo đã tạo kết quả trong báo cáo; làm rõ không có metric bệnh nhân và synthetic không phải bằng chứng lâm sàng.
- **Kiểm chứng:** DOCX là gói ZIP/XML hợp lệ; trường mục lục tự động còn tồn tại; bảng nguồn dữ liệu và metric Synthetic MVP được kiểm tra lại.
- **Giới hạn:** Chưa kiểm tra trực quan bố cục/phân trang trong Word sau lần sửa nội dung này.
- **Quyết định:** Giữ GATE 1 không đạt và quyền truy cập MIMIC-IV ở trạng thái chờ phê duyệt; không thay thế outcome hoặc nguồn dữ liệu để tạo kết quả lâm sàng.
- **Bước tiếp theo:** Mở Word, cập nhật mục lục/số trang và rà soát theo mẫu chính thức của Khoa trước khi nộp.

### Mẫu log cho lần cập nhật tiếp theo

```text
### Log XXX – [Tên tác vụ]

- **Ngày/giờ:**
- **Trạng thái trước:**
- **Trạng thái sau:**
- **Tác vụ đã thực hiện:**
- **Script/lệnh đã chạy:**
- **File đầu ra:**
- **Kết quả thực tế:**
- **Lỗi/giới hạn:**
- **Quyết định:**
- **Bước tiếp theo:**
```

---

## 9. Tài liệu tham khảo và nguồn dữ liệu

- PhysioNet Challenge 2012: https://physionet.org/content/challenge-2012/1.0.0/
- Challenge 2012 description: https://physionet.org/content/challenge-2012/1.0.0/
- PhysioNet general information: https://physionet.org/

Agent phải ưu tiên tài liệu chính thức của PhysioNet để xác minh định nghĩa biến, mã hóa, giấy phép và điều kiện truy cập. Nếu tài liệu và dữ liệu thực tế có điểm không nhất quán, ghi nhận và yêu cầu xác minh; không tự chọn cách diễn giải thuận tiện.
