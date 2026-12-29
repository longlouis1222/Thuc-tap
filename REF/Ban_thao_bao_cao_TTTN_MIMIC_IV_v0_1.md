# BẢN THẢO BÁO CÁO THỰC TẬP TỐT NGHIỆP – v0.1

**Học viên:** Nguyễn Huy Long  
**Chuyên ngành:** Hệ thống thông tin – 8.48.01.04  
**Người hướng dẫn:** TS. Đào Thị Thúy Quỳnh  
**Đề tài:** Xây dựng mô hình học máy theo thời gian có khả năng giải thích để dự đoán sớm diễn biến xấu của bệnh nhân từ chuỗi dấu hiệu sinh tồn  
**Dataset dự kiến:** MIMIC-IV v3.1 – đang chờ PhysioNet Credentialing.
**Thời điểm khẩn trương:** Báo cáo nộp theo deadline 31/12/2026; phần thực nghiệm MIMIC-IV chưa thể kết luận trong thời điểm này.

> **Quy ước học thuật:** Bản thảo này phân biệt nội dung phương pháp, dữ liệu mô phỏng và kết quả trên MIMIC-IV. Dữ liệu tổng hợp chỉ dùng kiểm thử pipeline; không được trình bày như dữ liệu bệnh nhân thật hoặc dùng để kết luận nghiên cứu. Các nội dung phụ thuộc dữ liệu thực tế được ghi rõ là dự kiến hoặc chưa xác nhận.

# I. KẾ HOẠCH TRIỂN KHAI SONG SONG

## Giai đoạn A – kiểm thử kỹ thuật bằng dữ liệu mô phỏng
- Xây dựng schema dữ liệu theo thời gian.
- Kiểm thử preprocessing, missing-value handling và temporal alignment.
- Tạo current-value, temporal-feature và sequence representations.
- Kiểm thử pipeline huấn luyện, metric, biểu đồ và prototype.
- Gắn nhãn mọi kết quả là “Kết quả mô phỏng trên dữ liệu tổng hợp”.

## Giai đoạn B – thực nghiệm MIMIC-IV
Sau khi được cấp quyền, thực hiện dataset audit; xác định cohort, outcome, index time, observation window và prediction horizon; chạy lại toàn bộ pipeline; thay thế kết quả mô phỏng bằng kết quả thực nghiệm thật.

Không dùng kết quả giai đoạn A để trả lời chính thức RQ1–RQ4.

---

# CHƯƠNG 1. CƠ SỞ LÝ LUẬN VÀ TỔNG QUAN NGHIÊN CỨU

## 1.1. Tổng quan bài toán phát hiện sớm diễn biến xấu của bệnh nhân

Trong quá trình theo dõi và chăm sóc người bệnh, tình trạng lâm sàng có thể thay đổi theo thời gian. Những thay đổi này có thể được phản ánh một phần thông qua các dấu hiệu sinh tồn như nhịp tim, nhịp thở, huyết áp, độ bão hòa oxy ngoại vi (SpO₂) và nhiệt độ cơ thể. Việc nhận diện sớm các dấu hiệu cho thấy tình trạng người bệnh có xu hướng xấu đi có ý nghĩa trong việc hỗ trợ nhân viên y tế ưu tiên theo dõi và đánh giá phù hợp.

Cần phân biệt giữa **đánh giá trạng thái hiện tại** và **dự báo nguy cơ trong tương lai gần**. Đánh giá trạng thái hiện tại tập trung xác định tình trạng người bệnh tại thời điểm quan sát. Ngược lại, dự báo sớm sử dụng thông tin đã ghi nhận trước thời điểm dự báo để ước lượng khả năng xuất hiện một biến cố hoặc trạng thái bất lợi trong một khoảng thời gian tiếp theo. Sự phân biệt này ảnh hưởng trực tiếp đến cách xây dựng nhãn, lựa chọn cửa sổ quan sát và thiết kế mô hình.

Trong phạm vi đề tài, “diễn biến xấu” được xem là một **outcome nghiên cứu cần được định nghĩa bằng tiêu chí có thể quan sát và tái lập trên bộ dữ liệu**. Không mặc định một dấu hiệu sinh tồn đơn lẻ là outcome. Tiêu chí outcome cuối cùng, thời điểm index, observation window và prediction horizon sẽ được xác định sau khi kiểm tra khả năng đáp ứng của MIMIC-IV và đối chiếu với các nghiên cứu liên quan.

Đề tài tiếp cận bài toán theo hướng hỗ trợ dự báo nguy cơ, không xây dựng công cụ chẩn đoán hoặc đưa ra quyết định điều trị tự động. Prototype chỉ minh họa risk score/risk trend, thông tin giải thích và cơ chế cảnh báo hỗ trợ giám sát.

## 1.2. Hệ thống cảnh báo sớm trong theo dõi bệnh nhân

Early Warning Systems (EWS) là nhóm phương pháp hỗ trợ nhận diện người bệnh có nguy cơ diễn biến xấu thông qua các thông số sinh lý và quy tắc đánh giá được xác định trước. Một ví dụ tiêu biểu là National Early Warning Score 2 (NEWS2), trong đó các dấu hiệu sinh tồn được chuyển thành điểm theo ngưỡng quy định và kết hợp để hỗ trợ phân tầng mức độ cảnh báo [1]. Các hệ thống truyền thống có ưu điểm là quy tắc tương đối rõ ràng, dễ triển khai và thuận tiện cho việc giải thích.

Tuy nhiên, cách tiếp cận dựa trên ngưỡng có thể chưa khai thác đầy đủ thông tin về xu hướng thay đổi của dấu hiệu sinh tồn qua nhiều thời điểm. Hai người bệnh có cùng giá trị dấu hiệu sinh tồn tại thời điểm hiện tại có thể có diễn biến trước đó khác nhau: một người ổn định trong thời gian dài, trong khi người còn lại đang có xu hướng xấu đi. Nếu chỉ sử dụng giá trị tại một thời điểm, sự khác biệt về diễn biến này có thể không được phản ánh đầy đủ.

Các tổng quan về EWS đã xem xét hiệu quả của điểm cảnh báo sớm trong nhận diện tình trạng xấu đi ở bệnh nhân nhập viện [2]. Các nghiên cứu về Machine Learning-based Early Warning Systems cho thấy hướng tiếp cận dựa trên dữ liệu là một hướng nghiên cứu đáng quan tâm, nhưng cần đánh giá cẩn trọng về chất lượng dữ liệu, thiết kế xác thực và khả năng ứng dụng [3].

Do đó, đề tài không đặt mục tiêu thay thế EWS truyền thống. Nghiên cứu xem xét liệu việc khai thác thông tin theo thời gian bằng mô hình học máy có thể bổ sung giá trị dự báo so với cách biểu diễn chỉ sử dụng giá trị hiện tại hay không.

## 1.3. Dữ liệu dấu hiệu sinh tồn theo thời gian

Dữ liệu dấu hiệu sinh tồn thường được ghi nhận lặp lại trong quá trình theo dõi người bệnh. Khi được tổ chức theo trục thời gian, dữ liệu có thể biểu diễn dưới dạng chuỗi quan sát gồm thời điểm ghi nhận, loại dấu hiệu sinh tồn và giá trị tương ứng. Đây là dạng dữ liệu longitudinal, trong đó thứ tự và khoảng cách thời gian giữa các lần đo có thể mang thông tin quan trọng.

Các dấu hiệu sinh tồn định hướng trong đề tài gồm nhịp tim (HR), nhịp thở (RR), SpO₂, huyết áp (BP) và nhiệt độ. Đây là tập biến định hướng theo đề cương, không có nghĩa tất cả biến chắc chắn được sử dụng trong mô hình cuối cùng. Việc lựa chọn cần dựa trên dataset audit, bao gồm mức độ đầy đủ, tần suất ghi nhận, tính hợp lệ, đơn vị đo và khả năng căn chỉnh thời gian.

Thông tin temporal có thể được khai thác ở nhiều mức độ. Giá trị tại thời điểm gần nhất phản ánh trạng thái hiện tại; các đặc trưng được tính trên cửa sổ thời gian có thể mô tả mức độ, xu hướng và biến thiên; trong khi sequence representation giữ lại chuỗi quan sát theo thứ tự để mô hình học quan hệ phụ thuộc theo thời gian. Tổng quan về giá trị của xu hướng dấu hiệu sinh tồn cung cấp cơ sở cho việc xem xét diễn biến theo thời gian [4].

Đề tài xem xét ba dạng biểu diễn:
1. **Current-value representation:** giá trị gần nhất của các dấu hiệu sinh tồn tại thời điểm dự báo.
2. **Temporal-feature representation:** đặc trưng tổng hợp trên cửa sổ quan sát như trung bình, độ lệch chuẩn, mức thay đổi, độ dốc xu hướng và thời gian duy trì bất thường; danh sách thực tế phụ thuộc dữ liệu.
3. **Sequence representation:** chuỗi quan sát theo thời gian để mô hình học cấu trúc tuần tự.

## 1.4. Machine Learning trong dự báo diễn biến lâm sàng

Machine Learning cho phép xây dựng mô hình dự báo từ dữ liệu quan sát thay vì chỉ dựa trên một tập quy tắc ngưỡng cố định. Trong bài toán dự báo diễn biến lâm sàng, mô hình có thể khai thác đồng thời nhiều dấu hiệu sinh tồn và các đặc trưng được xây dựng từ dữ liệu. Các tổng quan đã khảo sát việc sử dụng Machine Learning trong hệ thống cảnh báo sớm và dự báo clinical deterioration [3], [5].

Để đánh giá vai trò của cách biểu diễn dữ liệu, nghiên cứu cần thiết kế các nhóm mô hình có tính so sánh. Logistic Regression có thể làm baseline; Random Forest và các mô hình gradient boosting đại diện nhóm tree-based; LSTM hoặc GRU có thể được xem xét cho sequence representation nếu dữ liệu đáp ứng yêu cầu. Không mặc định tất cả mô hình đều phải triển khai; lựa chọn cuối cùng cần cân bằng giữa tính phù hợp dữ liệu, khả năng so sánh công bằng, thời gian và khả năng giải thích.

## 1.5. Temporal Machine Learning và biểu diễn dữ liệu theo thời gian

Với mỗi bệnh nhân \(i\) tại mốc dự báo \(t\), observation window \([t-W,t]\) chứa các quan sát dấu hiệu sinh tồn có timestamp không vượt quá \(t\). Current-value representation dùng quan sát hợp lệ gần nhất trước hoặc tại \(t\). Temporal-feature representation tính trung bình, độ lệch chuẩn, min, max, thay đổi \(\Delta x=x_t-x_{t-k}\), độ dốc hồi quy tuyến tính và tỷ lệ missingness trong cửa sổ. Chỉ các quan sát nằm trong cửa sổ được phép tham gia tính đặc trưng.

Sequence representation biểu diễn chuỗi theo các interval cố định:
\[
X_i^{seq}=\{x_{i,t-W+1},x_{i,t-W+2},...,x_{i,t}\}
\]
Khoảng trống dữ liệu không được nội suy bằng quan sát tương lai. Với mô hình chuỗi, missing values có thể được giữ dưới dạng masking hoặc padding kèm missing indicator, tùy quy tắc tiền xử lý đã được xác định trước.

Prediction horizon \((t,t+H]\) chỉ được dùng để xác định nhãn sau khi Index Time đã được cố định. Các representation phải dùng cùng cohort, Index Time, Outcome, horizon và split để bảo đảm so sánh công bằng.

## 1.6. Explainable AI trong dự báo nguy cơ

Explainable AI (XAI) hỗ trợ con người hiểu các yếu tố đóng góp vào dự báo của mô hình. Trong đề tài, SHAP được xem xét làm phương pháp chính để phân tích đóng góp đặc trưng ở mức tổng thể và từng trường hợp. SHAP dựa trên Shapley values và được giới thiệu như một cách tiếp cận thống nhất để diễn giải dự đoán của mô hình [6].

Với dữ liệu theo thời gian, việc giải thích không nên chỉ dừng ở thứ hạng đặc trưng tĩnh. Cần xem xét các đặc trưng temporal như mức thay đổi, xu hướng, biến thiên hoặc thời gian duy trì trạng thái bất thường. SHAP giải thích hành vi dự báo của mô hình trên dữ liệu, không chứng minh quan hệ nhân quả và không thay thế đánh giá chuyên môn lâm sàng.

## 1.7. Đánh giá hệ thống cảnh báo và gánh nặng cảnh báo

Hiệu năng phân loại chưa phản ánh đầy đủ tính hữu ích của cơ chế cảnh báo. Khi xác suất dự báo được chuyển thành cảnh báo thông qua alert threshold, ngưỡng lựa chọn ảnh hưởng đến số trường hợp được phát hiện, tỷ lệ cảnh báo đúng và số cảnh báo sai.

Ngoài AUROC và AUPRC, nghiên cứu dự kiến xem xét sensitivity, precision/PPV, calibration, detection lead time và false-alarm burden. Cần định nghĩa cách đếm cảnh báo ở cấp bệnh nhân hoặc ICU stay để tránh đếm lặp nhiều cảnh báo cho cùng một diễn biến. Alert fatigue là vấn đề cần cân nhắc trong thiết kế hệ thống hỗ trợ quyết định; tổng quan về đo lường alert fatigue cung cấp cơ sở để xem xét gánh nặng cảnh báo bên cạnh hiệu năng dự báo [7].

## 1.8. Tổng quan các nghiên cứu liên quan

Các tài liệu trong đề cương gồm: EWS [1], [2]; Machine Learning-based EWS [3]; giá trị xu hướng dấu hiệu sinh tồn [4]; tổng quan mô hình dự báo clinical deterioration [5]; SHAP [6]; alert fatigue [7]; so sánh ML và hồi quy truyền thống [8]; mô hình sử dụng một số dấu hiệu sinh tồn giới hạn [9]; dự báo dựa trên time-series vital signs [10]; deep learning trên chuỗi dấu hiệu sinh tồn [11]; và interpretable machine learning cho dự báo deterioration [12].

| Nhóm nghiên cứu | Kiểu dữ liệu/Outcome | Điểm liên quan | Hạn chế |
|---|---|---|---|
| NEWS2 và EWS truyền thống [1], [2] | Vital signs; tình trạng xấu đi hoặc sự kiện lâm sàng | Ngưỡng rõ ràng, dễ triển khai | Có thể chưa mô tả đầy đủ xu hướng và quan hệ phi tuyến |
| ML-based early warning [3], [5] | ICU hoặc ward; nhiều định nghĩa deterioration | Khai thác đồng thời nhiều biến | Outcome, cohort và horizon khác nhau giữa nghiên cứu |
| Time-series vital signs [4], [10] | Chuỗi dấu hiệu sinh tồn | Xu hướng có thể bổ sung thông tin | Cần kiểm soát missingness và căn chỉnh thời gian |
| Deep learning chuỗi [11] | Sequence; outcome tùy nghiên cứu | Học phụ thuộc theo thời gian | Kén dữ liệu, khó giải thích, cần calibration |
| Interpretable ML [6], [12] | Dữ liệu bảng hoặc chuỗi | Feature/temporal contribution | SHAP giải thích mô hình, không chứng minh nhân quả |
| Alert burden [7] | Ngưỡng cảnh báo | Kết hợp sensitivity, PPV, false alarms và lead time | Cách đếm episode cần định nghĩa trước |

## 1.9. Khoảng trống nghiên cứu và câu hỏi nghiên cứu

Khoảng trống nghiên cứu tập trung vào nhu cầu tích hợp và đánh giá có hệ thống các thành phần temporal representation, risk prediction, explainability và clinical alert usefulness trên dữ liệu dấu hiệu sinh tồn theo thời gian.

**Longitudinal Vital Signs → Temporal Representation → Risk Prediction → Explainability → Alert Threshold → Lead Time & False-Alarm Evaluation.**

Bốn câu hỏi nghiên cứu giữ nguyên theo đề cương:
- **RQ1:** Temporal information có cải thiện dự báo so với current-value representation hay không?
- **RQ2:** Các nhóm mô hình và cách biểu diễn dữ liệu khác nhau có hiệu quả như thế nào?
- **RQ3:** Những thay đổi và xu hướng nào đóng góp vào nguy cơ và có thể được giải thích như thế nào?
- **RQ4:** Alert thresholds ảnh hưởng như thế nào đến sensitivity, PPV, detection lead time và false-alarm burden?

---

# CHƯƠNG 2. DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU

## 2.1. Dữ liệu nghiên cứu và bài toán dự báo

### 2.1.1. Nguồn dữ liệu
Nghiên cứu dự kiến sử dụng MIMIC-IV thông qua PhysioNet. Tại thời điểm lập bản thảo, học viên đã gửi hồ sơ Credentialing và đang chờ xét duyệt. Việc truy cập, tải dữ liệu và kiểm tra cấu trúc thực tế chưa hoàn tất. Phiên bản dự kiến là MIMIC-IV v3.1; sau khi được cấp quyền cần ghi nhận phiên bản, ngày truy cập, module và bảng thực tế được sử dụng.

Để kiểm tra tính khả thi trước thời hạn nộp, đã tải PhysioNet/CinC Challenge 2012 Set A làm dataset kiểm thử tạm thời. Audit thực tế trên 4000 lượt ICU (`RecordID`) cho thấy 3989 lượt có ít nhất 24 giờ dữ liệu và 2529 lượt có ít nhất một quan sát `MechVent=1`. Không quan sát được bất kỳ chuyển trạng thái `0 -> 1` hoặc `1 -> 0`. Do đó dữ liệu không cung cấp bằng chứng đủ tin cậy để định nghĩa và xây dựng nhãn khởi phát thở máy cơ học mới. Kết quả này là kết luận dừng GATE 1, không phải kết quả mô hình.

Challenge 2012 không được dùng thay cho MIMIC-IV và không được mô tả là một nguồn dữ liệu độc lập đối với hệ sinh thái MIMIC. Mọi kết quả từ dataset này chỉ được báo cáo như một kết quả dataset audit tạm thời.

### 2.1.2. Các bảng dự kiến khảo sát

| Module | Bảng | Mục đích dự kiến |
|---|---|---|
| ICU | `chartevents` | Khảo sát các lần ghi nhận dấu hiệu sinh tồn |
| ICU | `d_items` | Tra cứu ý nghĩa các `itemid` |
| ICU | `icustays` | Xác định lần nằm ICU và mốc thời gian |
| HOSP | `patients` | Thông tin nhân khẩu học cơ bản nếu cần |
| HOSP | `admissions` | Thông tin đợt nhập viện nếu cần |

Đây là kế hoạch khảo sát, chưa phải xác nhận tất cả bảng sẽ được dùng trong tập cuối cùng.

### 2.1.3. Cohort, outcome và mốc dự báo

| Thành phần | Quyết định cần thực hiện |
|---|---|
| Cohort | Tiêu chí chọn ICU stay; tiêu chí tuổi và loại trừ |
| Prediction unit | Dự kiến một ICU stay hoặc một landmark time hợp lệ |
| Index time | Mốc mô hình tạo dự báo |
| Observation window | Khoảng dữ liệu quá khứ dùng làm đầu vào |
| Prediction horizon | Khoảng thời gian tương lai cần dự báo |
| Outcome | Biến cố/tiêu chí diễn biến xấu có thể xác định từ dữ liệu |
| Input features | Dấu hiệu sinh tồn đủ chất lượng và tần suất ghi nhận |

Không điền giá trị cụ thể trước khi kiểm tra dữ liệu và xác định outcome có thể tái lập.

## 2.2. Tiền xử lý và chuẩn bị dữ liệu

Quy trình dự kiến trên MIMIC-IV gồm: kiểm tra schema, kiểu dữ liệu, đơn vị đo và khóa liên kết; ánh xạ `itemid`; kiểm tra missing values, bản ghi trùng và giá trị ngoài phạm vi hợp lý; chuẩn hóa đơn vị; căn chỉnh thời gian; xác định cohort và index time; xây dựng nhãn theo outcome/horizon; chia train/validation/test để tránh leakage.

Trong audit Challenge 2012, các tệp Set A được đọc theo cấu trúc `Time, Parameter, Value`; timestamp được đổi sang giờ tương đối để thống kê thời lượng và thứ tự quan sát. Audit đếm riêng biến `MechVent` thực sự xuất hiện trong file. Không điền giá trị cho bản ghi thiếu, không nội suy trạng thái thở máy và không coi thiếu dòng là `MechVent=0`. Kết quả kiểm tra cấu trúc được dùng để quyết định tính khả thi của outcome, không tạo ra tập huấn luyện.

Các tham số tiền xử lý như imputation, scaling và lựa chọn đặc trưng phải được ước lượng trên train rồi áp dụng cho validation/test. Không sử dụng thông tin tương lai của index time để tạo đặc trưng đầu vào. Các bước này chưa được fit trên dữ liệu Challenge 2012 vì GATE 1 không đạt.

## 2.3. Xây dựng temporal representations

- Current-value: giá trị gần nhất trước hoặc tại index time theo quy tắc đã định; chưa tạo trên dữ liệu này.
- Temporal-feature: đặc trưng thống kê và xu hướng được tính hoàn toàn trong observation window; chưa tạo trên dữ liệu này.
- Sequence: chuỗi giá trị theo các mốc thời gian, có quy tắc xử lý khoảng trống và độ dài chuỗi; chưa tạo trên dữ liệu này.

Các representation phải dùng cùng cohort, index time, outcome, prediction horizon và cách chia tập để bảo đảm so sánh công bằng.

## 2.4. Xây dựng mô hình dự báo

Nhóm mô hình dự kiến gồm Logistic Regression làm baseline; Random Forest và/hoặc Gradient Boosting cho nhóm tree-based; LSTM hoặc GRU cho sequence representation nếu dữ liệu đáp ứng yêu cầu. Huấn luyện trên train, lựa chọn cấu hình trên validation và báo cáo cuối cùng trên test. Không sử dụng test set để điều chỉnh siêu tham số hoặc chọn ngưỡng. Trong thực nghiệm Challenge 2012 lần này không có mô hình nào được huấn luyện vì chưa xác định được nhãn sự kiện thở máy mới đủ tin cậy.

## 2.5. Thiết kế thực nghiệm và đánh giá

| Nhóm | Chỉ số | Mục đích |
|---|---|---|
| Discrimination | AUROC, AUPRC | Khả năng phân biệt |
| Threshold-based | Sensitivity, Precision/PPV, F1 | Đánh giá tại ngưỡng |
| Calibration | Brier score, calibration curve | Độ phù hợp xác suất |
| Alert utility | Detection lead time, false alarms, alert burden | Tính hữu ích của cảnh báo |

Cần báo cáo số lượng mẫu và tỷ lệ outcome. Với dữ liệu mất cân bằng, không sử dụng accuracy làm chỉ số duy nhất.

Các chỉ số trong bảng là kế hoạch đánh giá sau khi outcome được xác lập. Không có AUROC, AUPRC, sensitivity, PPV, calibration, threshold hoặc false-alarm metric nào được tính cho Challenge 2012 trong đợt audit này.

## 2.6. Explainable AI

SHAP dự kiến được sử dụng để phân tích đóng góp đặc trưng ở mức tổng thể và cá thể. Với temporal-feature representation, phân tích các đặc trưng như mức thay đổi, độ dốc, trung bình cửa sổ và biến thiên. Với sequence model, kỹ thuật giải thích cần phù hợp kiến trúc; không mặc định áp dụng giống hệt cho mọi mô hình. Vì không huấn luyện mô hình trên Challenge 2012, nghiên cứu chưa có kết quả SHAP.

## 2.7. Đánh giá alert threshold và false-alarm burden

Sau khi xác lập outcome và huấn luyện mô hình, khảo sát nhiều ngưỡng xác suất. Tại mỗi ngưỡng, tính sensitivity, PPV, số cảnh báo, số cảnh báo sai và detection lead time theo quy tắc đếm đã định trước. Cần quy định cách gộp các dự báo liên tiếp thành một episode cảnh báo, cooldown nếu sử dụng và cách xác định cảnh báo sớm nhất trước outcome. Đợt audit này không sinh score hoặc timestamp sự kiện, do đó không có đánh giá cảnh báo.

## 2.8. Quy trình tổng thể

Quy trình đầy đủ dự kiến: **Dataset Audit → Cohort Construction → Data Preprocessing → Temporal Representation → Model Training → Prediction & Calibration Evaluation → Explainable AI → Alert Threshold Analysis → Lead Time & False-Alarm Evaluation → Prototype.**

Với Challenge 2012, quy trình dừng sau Dataset Audit vì GATE 1 không đạt. Bước tiếp theo cho câu hỏi nghiên cứu chính là kiểm tra quyền truy cập MIMIC-IV; sau khi được cấp quyền, phải audit outcome trên dataset chính trước khi tiếp tục các bước còn lại. Các phép thử kỹ thuật không có outcome, nếu được thực hiện, chỉ được báo cáo riêng và không trả lời RQ1–RQ4.

---

# CHƯƠNG 3. THỰC NGHIỆM, KẾT QUẢ VÀ ĐÁNH GIÁ

> Kết quả dưới đây giới hạn ở Dataset Audit Challenge 2012. Chưa có kết quả dự báo MIMIC-IV; không diễn giải nội dung này như đánh giá hiệu năng mô hình.

## 3.1. Thiết kế thực nghiệm và phân tích dữ liệu
- Môi trường thực nghiệm: Python 3.12.10; dữ liệu Set A được tải từ nguồn chính thức của PhysioNet.
- Dataset audit: 4000 RecordID, 3989 RecordID có dữ liệu kéo dài ít nhất 24 giờ, 0 lỗi phân tích file.
- Phân bố dấu hiệu sinh tồn: HR 3937/4000 RecordID có quan sát; Temp 3936/4000; MAP 2792/4000; SysABP/DiasABP 2799/4000; SaO2 1792/4000; RespRate 1101/4000.
- Kết quả audit `MechVent`: 2529 RecordID có ít nhất một quan sát giá trị 1; không quan sát được giá trị 0, cũng không quan sát được chuyển trạng thái 0 -> 1 hoặc 1 -> 0.
- Outcome và cửa sổ: chưa tạo nhãn khởi phát thở máy, observation window/prediction horizon chưa được đưa vào huấn luyện vì GATE 1 không đạt.
- Chia tập và leakage: không thực hiện split huấn luyện trên nhãn biến cố vì nhãn không hợp lệ.

Kết luận: thực nghiệm dự báo khởi phát thở máy bằng Challenge 2012 dừng lại ở GATE 1. Không thay Outcome bằng tử vong trong viện, không tạo nhãn composite và không báo cáo metric mô hình không tồn tại.

## 3.2. Kết quả so sánh temporal representations và mô hình
- **Chưa có kết quả MIMIC-IV hoặc Challenge 2012 hợp lệ cho mục này.**
- Không thực hiện huấn luyện model để không vi phạm GATE 1.
- RQ1 và RQ2 sẽ được trả lời sau khi MIMIC-IV được cấp quyền và outcome/prediction horizon được xác định.

## 3.3. Phân tích Explainable AI và temporal patterns
- Chưa có kết quả SHAP.
- Không tạo biểu đồ SHAP hoặc feature importance giả.
- RQ3 sẽ được trả lời sau khi có mô hình thực sự được huấn luyện trên dataset chính.

## 3.4. Đánh giá alert thresholds, detection lead time và false-alarm burden
- Chưa có threshold, detection lead time hoặc false-alarm burden hợp lệ.
- Không báo cáo chỉ số cảnh báo trên dữ liệu khi timestamp của biến cố không được xác minh.
- RQ4 sẽ được trả lời sau khi outcome chính và quy tắc episode cảnh báo được xác định trên MIMIC-IV.

## 3.5. Thảo luận, hạn chế và Clinical Decision Support Prototype

Audit cho thấy Set A có đủ 4000 RecordID và 3989 RecordID có ít nhất 24 giờ dữ liệu, nhưng bản ghi `MechVent` không thể hiện quan sát giá trị 0 hoặc chuyển trạng thái `0 -> 1`. Vì vậy không thể xác định đáng tin cậy nhóm không biến cố hay thời điểm khởi phát thở máy mới chỉ từ các bản ghi được audit. Kết luận này giới hạn ở khả năng xây dựng nhãn từ Set A theo thiết kế hiện tại; không chứng minh rằng mọi phân tích thời gian trên Challenge 2012 đều bất khả thi.

Hạn chế chính là MIMIC-IV, dataset nghiên cứu chính, đang chờ quyền truy cập; định nghĩa outcome tổng hợp, cohort và kết quả mô hình chưa được xác minh trên dữ liệu này. Challenge 2012 chỉ được dùng cho dataset audit tạm thời, không thay thế MIMIC-IV. Do chưa có mô hình, không thể kết luận về RQ1–RQ4, XAI, hiệu quả cảnh báo hoặc tính hữu ích lâm sàng.

Prototype hiện chưa được triển khai hoặc đánh giá. Nếu được xây dựng ở giai đoạn sau, prototype chỉ minh họa luồng risk score/risk trend → explanation → alert; không chẩn đoán, không đề xuất điều trị tự động và không được mô tả là đã xác thực trong bệnh viện.

## 3.6. Kết luận và hướng phát triển

Trong phạm vi thực hiện trước hạn nộp, nghiên cứu đã hoàn tất kiểm tra môi trường, tải dữ liệu PhysioNet/CinC Challenge 2012 Set A và thực hiện audit có thể tái lập trên 4000 RecordID. Audit ghi nhận 3989 RecordID có ít nhất 24 giờ dữ liệu, 2529 RecordID có quan sát `MechVent=1`, nhưng không ghi nhận giá trị 0 hoặc chuyển trạng thái `0 -> 1`. Vì vậy GATE 1 không đạt và nhánh dự báo khởi phát thở máy được dừng trước giai đoạn tạo nhãn và huấn luyện.

Kết quả trên không trả lời RQ1–RQ4 và không được xem là đánh giá hiệu năng của mô hình. Hướng phát triển là hoàn tất Credentialing MIMIC-IV, thực hiện audit dataset chính, xác định outcome có timestamp đáng tin cậy, sau đó mới xây dựng nhãn, huấn luyện baseline và đánh giá theo quy trình đã đề xuất. Mọi kết luận về hiệu quả dự báo, giải thích hoặc cảnh báo cần chờ các thực nghiệm này.

---

# PHỤ LỤC A. QUY ƯỚC THỰC NGHIỆM MÔ PHỎNG

Dữ liệu tổng hợp chỉ nhằm kiểm tra cấu trúc dữ liệu, pipeline tiền xử lý, temporal representations, huấn luyện mô hình, tính metric, sinh biểu đồ và prototype. Cần lưu mã sinh dữ liệu, random seed, quy tắc sinh biến, quy tắc tạo nhãn, tỷ lệ lớp và cấu hình thực nghiệm.

Mọi bảng/biểu đồ từ dữ liệu tổng hợp phải ghi rõ: **“Kết quả mô phỏng trên dữ liệu tổng hợp – không phải kết quả MIMIC-IV”**.

| Representation | Model | AUROC | AUPRC | Sensitivity | PPV | Brier score |
|---|---|---:|---:|---:|---:|---:|
| Current-value | Logistic Regression | Chưa chạy | Chưa chạy | Chưa chạy | Chưa chạy | Chưa chạy |
| Temporal-feature | Random Forest | Chưa chạy | Chưa chạy | Chưa chạy | Chưa chạy | Chưa chạy |
| Temporal-feature | Gradient Boosting | Chưa chạy | Chưa chạy | Chưa chạy | Chưa chạy | Chưa chạy |
| Sequence | LSTM/GRU | Chưa chạy | Chưa chạy | Chưa chạy | Chưa chạy | Chưa chạy |

---

# TÀI LIỆU THAM KHẢO

[1] Royal College of Physicians, *National Early Warning Score (NEWS) 2: Standardising the assessment of acute-illness severity in the NHS*, London, U.K.: Royal College of Physicians, 2017.

[2] M. E. Smith, J. C. Chiovaro, M. O'Neil, et al., “Early warning system scores for clinical deterioration in hospitalized patients: A systematic review,” *Annals of the American Thoracic Society*, vol. 11, no. 9, pp. 1454–1465, 2014, doi: 10.1513/AnnalsATS.201403-102OC.

[3] S. Muralitharan, W. Nelson, S. Di, M. McGillion, P. J. Devereaux, N. G. Barr, and J. Petch, “Machine Learning-Based Early Warning Systems for Clinical Deterioration: Systematic Scoping Review,” *Journal of Medical Internet Research*, vol. 23, no. 2, e25187, 2021, doi: 10.2196/25187.

[4] I. J. Brekke, L. H. Puntervoll, P. B. Pedersen, J. Kellett, and M. Brabrand, “The value of vital sign trends in predicting and monitoring clinical deterioration: A systematic review,” *PLOS ONE*, vol. 14, no. 1, e0210875, 2019, doi: 10.1371/journal.pone.0210875.

[5] S. Jahandideh, G. Ozavci, B. W. Sahle, A. Z. Kouzani, F. Magrabi, and T. Bucknall, “Evaluation of machine learning-based models for prediction of clinical deterioration: A systematic literature review,” *International Journal of Medical Informatics*, vol. 175, 105084, 2023, doi: 10.1016/j.ijmedinf.2023.105084.

[6] S. M. Lundberg and S.-I. Lee, “A Unified Approach to Interpreting Model Predictions,” in *Advances in Neural Information Processing Systems 30 (NeurIPS 2017)*, 2017.

[7] C. E. Ray, G. M. Wilson, A. M. Hughes, et al., “Alert fatigue measurement in clinical decision support: A systematic review,” *Journal of the American Medical Informatics Association*, 2026, doi: 10.1093/jamia/ocag064.

[8] M. M. Churpek et al., “Multicenter comparison of machine learning methods and conventional regression for predicting clinical deterioration on the wards,” *Critical Care Medicine*, vol. 44, no. 2, pp. 368–374, 2016, doi: 10.1097/CCM.0000000000001571.

[9] M. A. Akel, K. A. Carey, C. J. Winslow, M. M. Churpek, and D. P. Edelson, “Less is more: Detecting clinical deterioration in the hospital with machine learning using only age, heart rate, and respiratory rate,” *Resuscitation*, vol. 168, pp. 6–10, 2021, doi: 10.1016/j.resuscitation.2021.08.024.

[10] C.-F. Su, S.-I. Chiu, J.-S. R. Jang, F. Lai, et al., “Improved inpatient deterioration detection in general wards by using time-series vital signs,” *Scientific Reports*, vol. 12, art. no. 11901, 2022, doi: 10.1038/s41598-022-16195-2.

[11] S. Mehrdad, F. E. Shamout, Y. Wang, and S. F. Atashzar, “Deep learning for deterioration prediction of COVID-19 patients based on time-series of three vital signs,” *Scientific Reports*, vol. 13, art. no. 9968, 2023, doi: 10.1038/s41598-023-37013-3.

[12] S. B. Logothetis, D. Green, M. Holland, and N. Al Moubayed, “Predicting acute clinical deterioration with interpretable machine learning to support emergency care decision making,” *Scientific Reports*, vol. 13, art. no. 13563, 2023, doi: 10.1038/s41598-023-40661-0.
