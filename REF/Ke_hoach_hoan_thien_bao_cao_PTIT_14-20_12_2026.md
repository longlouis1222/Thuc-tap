# KẾ HOẠCH HOÀN THÀNH BÁO CÁO ĐỀ ÁN TỐT NGHIỆP THẠC SĨ

**Ngày chốt kế hoạch:** 14/12/2026\
**Hạn nộp dự kiến:** 20/12/2026\
**Trạng thái:** Kế hoạch thực hiện chính thức\
**Định hướng:** Giữ nguyên đề tài, dataset chính và phạm vi nghiên cứu
đã thống nhất.

------------------------------------------------------------------------

## 1. Mục tiêu và nguyên tắc thực hiện

### 1.1. Mục tiêu

Hoàn thiện báo cáo đề án tốt nghiệp đúng hạn 20/12/2026, bảo đảm:

1.  Nội dung có cấu trúc học thuật, nhất quán giữa mục tiêu, câu hỏi
    nghiên cứu, phương pháp và phần đánh giá.
2.  Mô tả rõ dữ liệu, quy trình xử lý, cách xây dựng mô hình và phương
    pháp đánh giá.
3.  Phân biệt minh bạch giữa kết quả thực nghiệm thực tế, kiểm thử kỹ
    thuật và các thực nghiệm dự kiến.
4.  Không đưa vào báo cáo số liệu, kết quả mô hình, biểu đồ hoặc nhận
    xét thực nghiệm chưa được xác minh.
5.  Ưu tiên hoàn thiện một báo cáo nhất quán, có căn cứ và đúng hạn thay
    vì mở rộng phạm vi hoặc bổ sung nội dung không cần thiết.

### 1.2. Nguyên tắc không thay đổi

-   Giữ nguyên hướng nghiên cứu: **dự đoán sớm diễn biến xấu của bệnh
    nhân từ chuỗi dấu hiệu sinh tồn bằng mô hình học máy theo thời gian
    có khả năng giải thích**.

-   Giữ nguyên tên đề tài:

    > **Xây dựng mô hình học máy theo thời gian có khả năng giải thích
    > để dự đoán sớm diễn biến xấu của bệnh nhân từ chuỗi dấu hiệu sinh
    > tồn**

-   **MIMIC-IV là bộ dữ liệu nghiên cứu chính**.

-   **PhysioNet Challenge 2019 chỉ được sử dụng để kiểm thử kỹ thuật
    pipeline**, không thay thế MIMIC-IV và không dùng nhãn sepsis của bộ
    dữ liệu này để kết luận về khả năng dự đoán diễn biến xấu nói chung.

-   MIMIC-IV Demo có thể dùng để kiểm tra cấu trúc bảng, câu truy vấn
    SQL và tính khả thi của quy trình; không dùng mẫu dữ liệu nhỏ này để
    đưa ra kết luận hiệu năng có tính khái quát.

-   Không chuyển sang eICU/HiRID hoặc đổi đề tài trong giai đoạn nước
    rút.

-   Không tự tạo số liệu bệnh nhân, số lượng ICU stay, tỷ lệ biến cố,
    kết quả mô hình, kết quả SHAP hoặc hiệu quả cảnh báo.

### 1.3. Lưu ý học thuật quan trọng

Nếu đến hạn nộp vẫn chưa được cấp quyền truy cập MIMIC-IV, báo cáo có
thể trình bày đầy đủ cơ sở lý thuyết, thiết kế phương pháp, quy trình dự
kiến và kết quả kiểm thử kỹ thuật trên dữ liệu phù hợp. Tuy nhiên,
**không được trình bày phần kiểm thử kỹ thuật đó như thực nghiệm chính
thức cho bài toán dự đoán diễn biến xấu trên MIMIC-IV**.

Việc thiếu thực nghiệm chính thức trên dataset chính có thể ảnh hưởng
đến mức độ hoàn thiện học thuật của đề án. Cần chủ động thông báo và xác
nhận với giảng viên hướng dẫn/hội đồng rằng phương án nộp báo cáo với
phần thực nghiệm MIMIC-IV đang chờ quyền truy cập có được chấp nhận hay
không.

------------------------------------------------------------------------

## 2. Phạm vi và thiết kế nghiên cứu đã thống nhất

### 2.1. Bài toán nghiên cứu

Bài toán hướng tới dự đoán nguy cơ diễn biến xấu của bệnh nhân ICU dựa
trên lịch sử các dấu hiệu sinh tồn được ghi nhận theo thời gian. Mô hình
sử dụng thông tin có sẵn tại thời điểm dự báo để ước lượng nguy cơ xuất
hiện biến cố trong một khoảng thời gian tương lai.

Đây là bài toán hỗ trợ đánh giá nguy cơ, không phải hệ thống chẩn đoán
tự động, chỉ định điều trị hoặc thay thế quyết định chuyên môn của nhân
viên y tế.

### 2.2. Dataset

  -----------------------------------------------------------------------
  Thành phần                          Quyết định
  ----------------------------------- -----------------------------------
  Dataset chính                       MIMIC-IV

  Dataset kiểm thử kỹ thuật           PhysioNet Challenge 2019

  MIMIC-IV Demo                       Chỉ dùng khảo sát schema, SQL và
                                      tính khả thi

  Trạng thái truy cập MIMIC-IV        Đang chờ phê duyệt tại thời điểm
                                      chốt kế hoạch

  Nguyên tắc báo cáo                  Chỉ công bố kết quả được tạo ra và
                                      xác minh từ dữ liệu thực tế
  -----------------------------------------------------------------------

### 2.3. Đơn vị phân tích và quần thể nghiên cứu

-   Đơn vị phân tích dự kiến: một lần lưu ICU (*ICU stay*).
-   Nếu một bệnh nhân có nhiều ICU stay, việc chia tập dữ liệu phải thực
    hiện theo `subject_id` để tránh dữ liệu của cùng một bệnh nhân xuất
    hiện đồng thời ở tập huấn luyện và tập kiểm tra.
-   Đối tượng nghiên cứu dự kiến là bệnh nhân trưởng thành có đủ dữ liệu
    dấu hiệu sinh tồn trong khoảng quan sát.
-   Tiêu chí tuổi, thời gian lưu ICU tối thiểu, yêu cầu về số lượng quan
    sát và các tiêu chí loại trừ sẽ được xác định sau khi kiểm tra dữ
    liệu MIMIC-IV thực tế.

### 2.4. Dấu hiệu sinh tồn và biến đầu vào

Nhóm biến đầu vào chính:

-   Nhịp tim (*Heart Rate -- HR*).
-   Nhịp thở (*Respiratory Rate -- RR*).
-   Huyết áp tâm thu (*Systolic Blood Pressure -- SBP*).
-   Huyết áp tâm trương (*Diastolic Blood Pressure -- DBP*).
-   Huyết áp trung bình (*Mean Arterial Pressure -- MAP*).
-   Độ bão hòa oxy ngoại vi (*SpO2*).
-   Nhiệt độ cơ thể (*Temperature*).

Các biến nhân khẩu học có thể được xem xét như thông tin ngữ cảnh. Một
số xét nghiệm như lactate, creatinine hoặc WBC chỉ nên đưa vào thí
nghiệm mở rộng nếu dữ liệu và thời gian cho phép. Trọng tâm của đề tài
vẫn là chuỗi dấu hiệu sinh tồn.

### 2.5. Cấu hình thời gian dự kiến

Các giá trị dưới đây là cấu hình làm việc ban đầu, chưa phải quyết định
cuối cùng:

  ------------------------------------------------------------------------
  Tham số                            Giá trị dự kiến Ghi chú
  --------------------- ---------------------------- ---------------------
  Khoảng quan sát                             24 giờ Lịch sử dữ liệu trước
  (*observation                                      thời điểm dự báo
  window*)                                           

  Khoảng dự báo                                6 giờ Khoảng thời gian
  (*prediction                                       tương lai cần dự đoán
  horizon*)                                          

  Tần suất lấy mẫu                             1 giờ Cần xác nhận sau khi
                                                     khảo sát dữ liệu

  Đơn vị dự báo          Mốc thời gian theo ICU stay Chỉ sử dụng dữ liệu
                                                     có sẵn đến mốc dự báo
  ------------------------------------------------------------------------

Các tham số trên phải được kiểm tra lại dựa trên mật độ dữ liệu, phân bố
biến cố và khả năng xây dựng nhãn. Không được giữ nguyên một cách máy
móc nếu dữ liệu thực tế không hỗ trợ.

### 2.6. Nhãn diễn biến xấu

Định hướng là xây dựng nhãn tổng hợp phản ánh các biến cố lâm sàng
nghiêm trọng. Các biến cố ứng viên gồm:

-   Khởi phát thở máy xâm nhập.
-   Bắt đầu sử dụng thuốc vận mạch.
-   Ngừng tim.
-   Tử vong trong ICU.

Đây mới là danh sách ứng viên. Cần xác minh định nghĩa vận hành, bảng dữ
liệu, thời điểm xảy ra và khả năng phân biệt can thiệp mới với can thiệp
đang diễn ra.

Đặc biệt:

-   Không coi mọi giờ tiếp tục thở máy hoặc tiếp tục dùng thuốc vận mạch
    là một biến cố mới.
-   Phải xác định thời điểm khởi phát biến cố đủ tin cậy.
-   Không gộp các biến cố thành nhãn tổng hợp nếu chưa xác định được quy
    tắc gán nhãn nhất quán.
-   Không dùng nhãn sepsis của PhysioNet Challenge 2019 làm nhãn thay
    thế cho diễn biến xấu nói chung.

### 2.7. Các hướng biểu diễn dữ liệu theo thời gian

Ba nhóm biểu diễn dự kiến:

1.  **Current-value representation:** sử dụng giá trị dấu hiệu sinh tồn
    tại thời điểm hoặc cửa sổ gần nhất.
2.  **Temporal-feature representation:** bổ sung các đặc trưng thống kê
    và xu hướng theo cửa sổ, ví dụ trung bình, độ lệch chuẩn, min, max,
    delta, slope và chỉ báo thiếu dữ liệu.
3.  **Sequence representation:** sử dụng chuỗi quan sát theo thời gian
    làm đầu vào cho mô hình chuỗi.

Mọi đặc trưng tại thời điểm dự báo chỉ được tính từ dữ liệu có timestamp
không vượt quá thời điểm đó. Không sử dụng thông tin tương lai để tạo
đặc trưng.

### 2.8. Mô hình dự kiến

Nhóm mô hình cơ sở:

-   Logistic Regression.
-   Random Forest.
-   XGBoost.

Mô hình chuỗi nâng cao, nếu thời gian và dữ liệu cho phép:

-   LSTM hoặc GRU.

Ưu tiên hoàn thành các mô hình cơ sở và so sánh công bằng giữa các cách
biểu diễn dữ liệu. Không mở rộng nhiều kiến trúc phức tạp nếu điều đó
làm ảnh hưởng đến tiến độ và khả năng kiểm chứng.

### 2.9. Đánh giá mô hình và hệ thống cảnh báo

Các chỉ số dự kiến:

-   PR-AUC.
-   ROC-AUC.
-   Recall/Sensitivity.
-   Precision/PPV.
-   F1-score.
-   Confusion matrix.
-   Brier score, nếu phù hợp với thiết kế đánh giá.

Ngoài đánh giá tại từng mốc thời gian, cần xem xét đánh giá ở mức sự
kiện cảnh báo:

-   Xác định cách gom các cảnh báo liên tiếp thành một episode.
-   Xác định đơn vị tính false alarm, chẳng hạn trên mỗi bệnh nhân hoặc
    mỗi 24 giờ theo dõi.
-   Chọn ngưỡng cảnh báo trên tập validation, không chọn dựa trên tập
    test.
-   Định nghĩa rõ detection lead time so với timestamp của biến cố.
-   Xem xét mối quan hệ giữa độ nhạy, PPV, thời gian cảnh báo sớm và
    gánh nặng cảnh báo giả.

### 2.10. Explainable AI

Sử dụng SHAP để phân tích:

-   Mức độ đóng góp của các đặc trưng trên toàn bộ tập dữ liệu (*global
    explanation*).
-   Đóng góp của đặc trưng đối với một dự báo cụ thể (*local
    explanation*).
-   Vai trò của giá trị hiện tại, xu hướng và biến động theo thời gian
    trong dự báo nguy cơ.

Diễn giải SHAP chỉ phản ánh đóng góp của đặc trưng đối với đầu ra mô
hình, không chứng minh quan hệ nhân quả và không thay thế đánh giá lâm
sàng.

------------------------------------------------------------------------

## 3. Cấu trúc báo cáo cần hoàn thiện

### Chương 1. CƠ SỞ LÝ LUẬN VÀ TỔNG QUAN NGHIÊN CỨU

  Mục   Nội dung
  ----- ---------------------------------------------------------------
  1.1   Tổng quan bài toán phát hiện sớm diễn biến xấu của bệnh nhân
  1.2   Hệ thống cảnh báo sớm trong theo dõi bệnh nhân
  1.3   Dữ liệu dấu hiệu sinh tồn theo thời gian
  1.4   Machine Learning trong dự báo diễn biến lâm sàng
  1.5   Temporal Machine Learning và biểu diễn dữ liệu theo thời gian
  1.6   Explainable AI trong dự báo nguy cơ
  1.7   Đánh giá hệ thống cảnh báo và gánh nặng cảnh báo
  1.8   Tổng quan các nghiên cứu liên quan
  1.9   Khoảng trống nghiên cứu và định hướng của đề án

**Trạng thái:** Đã có bản nháp các mục 1.1--1.9 trong quá trình làm
việc. Không viết lại toàn bộ nếu không có lỗi nội dung rõ ràng. Chỉ rà
soát tính nhất quán, trích dẫn và cách dùng thuật ngữ sau khi hoàn thiện
Chương 2.

### Chương 2. DỮ LIỆU VÀ PHƯƠNG PHÁP NGHIÊN CỨU

  -----------------------------------------------------------------------
  Mục                     Nội dung                Trạng thái
  ----------------------- ----------------------- -----------------------
  2.1                     Dữ liệu nghiên cứu và   Viết tiếp ngay
                          bài toán dự báo         

  2.2                     Tiền xử lý và chuẩn bị  Chưa hoàn thiện
                          dữ liệu                 

  2.3                     Xây dựng temporal       Chưa hoàn thiện
                          representations         

  2.4                     Xây dựng các mô hình dự Chưa hoàn thiện
                          báo                     

  2.5                     Thiết kế thực nghiệm và Chưa hoàn thiện
                          đánh giá mô hình        

  2.6                     Phương pháp Explainable Chưa hoàn thiện
                          AI                      

  2.7                     Đánh giá alert          Chưa hoàn thiện
                          threshold và            
                          false-alarm burden      

  2.8                     Quy trình tổng thể của  Chưa hoàn thiện
                          phương pháp nghiên cứu  
  -----------------------------------------------------------------------

Thứ tự viết được chốt:

**2.1 → 2.3 → 2.2 → 2.4 → 2.5 → 2.6 → 2.7 → 2.8**

Thứ tự này ưu tiên xác định bài toán và cách biểu diễn dữ liệu trước,
sau đó mới mô tả chi tiết tiền xử lý và mô hình.

### Chương 3. THỰC NGHIỆM, KẾT QUẢ VÀ ĐÁNH GIÁ

  -----------------------------------------------------------------------
  Mục                                 Nội dung
  ----------------------------------- -----------------------------------
  3.1                                 Thiết kế thực nghiệm và phân tích
                                      dữ liệu

  3.2                                 Kết quả so sánh temporal
                                      representations và mô hình dự báo

  3.3                                 Phân tích Explainable AI và
                                      temporal patterns

  3.4                                 Đánh giá alert thresholds,
                                      detection lead time và false-alarm
                                      burden

  3.5                                 Thảo luận, hạn chế và Clinical
                                      Decision Support Prototype
  -----------------------------------------------------------------------

Nội dung Chương 3 phải được triển khai theo trạng thái truy cập dữ liệu
thực tế, như quy định tại Mục 5. Không tạo tiêu đề hoặc bảng kết quả
khiến người đọc hiểu rằng thực nghiệm chính thức đã được thực hiện nếu
chưa có dữ liệu và kết quả xác minh.

------------------------------------------------------------------------

## 4. Kế hoạch thực hiện theo ngày

  -----------------------------------------------------------------------
  Ngày                    Công việc chính         Đầu ra cần đạt
  ----------------------- ----------------------- -----------------------
  **14/12**               Chốt phạm vi; kiểm tra  Phạm vi nghiên cứu được
                          trạng thái MIMIC-IV;    cố định; mục 2.1 có bản
                          thông báo giảng viên    hoàn chỉnh
                          hướng dẫn; viết mục 2.1 

  **15/12**               Viết mục 2.2 và 2.3     Hoàn thành mô tả tiền
                                                  xử lý và biểu diễn dữ
                                                  liệu theo thời gian

  **16/12**               Viết mục 2.4 và 2.5     Hoàn thành mô hình,
                                                  thiết kế thực nghiệm và
                                                  chỉ số đánh giá

  **17/12**               Viết mục 2.6, 2.7 và    Hoàn thành Chương 2
                          2.8                     

  **18/12**               Hoàn thiện Chương 3     Có nội dung thực nghiệm
                          theo trạng thái dataset trung thực, phân biệt
                                                  rõ kiểm thử kỹ thuật và
                                                  thực nghiệm chính

  **19/12**               Viết kết luận; rà soát  Bản báo cáo gần cuối,
                          tài liệu tham khảo;     sẵn sàng nộp
                          kiểm tra nhất quán;     
                          định dạng báo cáo       

  **20/12**               Kiểm tra Word/PDF, mục  Bản báo cáo cuối cùng
                          lục, bảng, hình, trích  
                          dẫn và nộp              
  -----------------------------------------------------------------------

### Phân bổ thời gian tương đối

  Nhóm công việc                      Tỷ trọng dự kiến
  --------------------------------- ------------------
  Chương 2                                         35%
  Chương 3                                         25%
  Rà soát Chương 1 và phần mở đầu                  15%
  Kết luận và tài liệu tham khảo                   15%
  Định dạng, kiểm tra cuối                         10%

Tỷ trọng là định hướng quản lý thời gian, có thể điều chỉnh theo tiến độ
thực tế. Không hy sinh việc kiểm tra tính đúng đắn của nội dung để chạy
theo số trang.

------------------------------------------------------------------------

## 5. Hai kịch bản triển khai Chương 3

### Kịch bản A --- Được cấp quyền truy cập MIMIC-IV kịp thời

Thực hiện theo thứ tự:

1.  Kiểm tra dữ liệu và schema.
2.  Xác định cohort và tiêu chí chọn mẫu.
3.  Trích xuất dấu hiệu sinh tồn và các biến cố ứng viên.
4.  Kiểm tra chất lượng dữ liệu, missingness, đơn vị đo và timestamp.
5.  Xây dựng nhãn và các mốc dự báo.
6.  Tạo các biểu diễn dữ liệu.
7.  Chia train/validation/test theo bệnh nhân.
8.  Huấn luyện mô hình cơ sở và mô hình chuỗi nếu khả thi.
9.  Đánh giá trên tập test độc lập.
10. Phân tích SHAP và ngưỡng cảnh báo nếu mô hình đáp ứng điều kiện.

Chỉ báo cáo những thí nghiệm thực sự đã chạy và có thể tái lập. Nếu
không đủ thời gian hoàn thành toàn bộ, ưu tiên pipeline tối thiểu có
kiểm soát chất lượng và ghi rõ phần chưa thực hiện.

### Kịch bản B --- Chưa được cấp quyền MIMIC-IV trước hạn nộp

Thực hiện theo nguyên tắc:

1.  Giữ MIMIC-IV là dataset chính thức trong thiết kế nghiên cứu.
2.  Trình bày phương pháp, tiêu chí cohort, quy trình trích xuất và
    thiết kế thực nghiệm dự kiến một cách đầy đủ.
3.  Sử dụng PhysioNet Challenge 2019 để kiểm thử các thành phần kỹ thuật
    có thể tái sử dụng, chẳng hạn:
    -   Đọc và kiểm tra dữ liệu.
    -   Xử lý missing values.
    -   Tạo đặc trưng theo thời gian.
    -   Huấn luyện mô hình thử nghiệm.
    -   Chạy quy trình SHAP.
    -   Kiểm tra logic threshold và alert.
4.  Ghi rõ đây là **kiểm thử kỹ thuật trên một bài toán và bộ nhãn
    khác**, không phải kết quả thực nghiệm chính thức của đề tài.
5.  Không dùng kết quả dự đoán sepsis để kết luận mô hình dự đoán diễn
    biến xấu tổng quát.
6.  Ghi rõ các thí nghiệm trên MIMIC-IV chưa được thực hiện do chưa có
    quyền truy cập dữ liệu.
7.  Nêu đây là hạn chế và hướng triển khai tiếp theo; không trình bày
    kết quả dự kiến như kết quả đã đạt được.

**Việc cần làm ngay:** thông báo giảng viên hướng dẫn về tình trạng chờ
phê duyệt MIMIC-IV và xin xác nhận liệu phương án báo cáo phương pháp +
kiểm thử kỹ thuật, trong khi thực nghiệm chính chờ quyền truy cập, có
được chấp nhận cho đợt nộp này hay không.

------------------------------------------------------------------------

## 6. Các quy tắc kỹ thuật và học thuật bắt buộc

### 6.1. Tránh rò rỉ dữ liệu (*data leakage*)

-   Chỉ sử dụng dữ liệu có timestamp tại hoặc trước thời điểm dự báo.
-   Không dùng dữ liệu thuộc khoảng dự báo tương lai để tạo đầu vào.
-   Chia dữ liệu theo `subject_id` trước khi tạo các tập huấn luyện,
    validation và test ở cấp bệnh nhân.
-   Imputation, scaling và feature selection phải được fit trên tập
    train; sau đó áp dụng cho validation/test.
-   Không sử dụng backward fill nếu thao tác này đưa thông tin tương lai
    vào quá khứ.
-   Tập test chỉ dùng cho đánh giá cuối cùng, không dùng để chọn mô hình
    hoặc threshold.

### 6.2. Đánh giá cảnh báo

-   Chọn threshold trên validation.
-   Định nghĩa rõ cách gom cảnh báo liên tiếp thành alert episode.
-   Nêu rõ đơn vị đo false alarm burden.
-   Định nghĩa detection lead time theo timestamp biến cố.
-   Báo cáo đồng thời các chỉ số chất lượng dự báo và chỉ số vận hành
    cảnh báo khi có đủ dữ liệu.

### 6.3. Trích dẫn và tài liệu tham khảo

-   Kiểm tra lại từng tài liệu trong citation registry trước khi đưa vào
    bản cuối.
-   Đối chiếu tác giả, tiêu đề, năm, tên tạp chí/hội nghị, DOI hoặc URL.
-   Không giữ trích dẫn chỉ vì đã xuất hiện trong bản nháp trước.
-   Bảo đảm mỗi trích dẫn trong nội dung có mục tương ứng trong danh mục
    tài liệu tham khảo và ngược lại.
-   Ưu tiên nguồn gốc học thuật và tài liệu chính thức của
    dataset/phương pháp.

### 6.4. Giới hạn diễn giải

Không khẳng định đề tài đã:

-   Chẩn đoán bệnh hoặc thay thế bác sĩ.
-   Được triển khai lâm sàng thực tế.
-   Được kiểm định tiền cứu.
-   Chứng minh hiệu quả điều trị hoặc cải thiện kết cục bệnh nhân.
-   Đạt hiệu quả trên MIMIC-IV nếu chưa chạy thực nghiệm trên bộ dữ liệu
    đó.

------------------------------------------------------------------------

## 7. Checklist theo dõi tiến độ

### Phạm vi và dữ liệu

-   [ ] Giữ nguyên tên đề tài và hướng dự đoán diễn biến xấu tổng quát.
-   [ ] Giữ MIMIC-IV là dataset chính.
-   [ ] Xác nhận trạng thái phê duyệt MIMIC-IV.
-   [ ] Thông báo giảng viên hướng dẫn về phương án dự phòng.
-   [ ] Không sử dụng PhysioNet Challenge 2019 như dataset chính hoặc
    nhãn thay thế.

### Chương 2

-   [ ] 2.1 Dữ liệu nghiên cứu và bài toán dự báo.
-   [ ] 2.2 Tiền xử lý và chuẩn bị dữ liệu.
-   [ ] 2.3 Temporal representations.
-   [ ] 2.4 Các mô hình dự báo.
-   [ ] 2.5 Thiết kế thực nghiệm và đánh giá.
-   [ ] 2.6 Explainable AI.
-   [ ] 2.7 Alert threshold và false-alarm burden.
-   [ ] 2.8 Quy trình tổng thể.

### Chương 3 và hoàn thiện báo cáo

-   [ ] Chốt kịch bản Chương 3 theo trạng thái dữ liệu.
-   [ ] Phân biệt kết quả thực nghiệm chính và kiểm thử kỹ thuật.
-   [ ] Không có số liệu hoặc kết quả chưa xác minh.
-   [ ] Hoàn thiện kết luận và hạn chế.
-   [ ] Kiểm tra trích dẫn và tài liệu tham khảo.
-   [ ] Kiểm tra mục lục, danh mục bảng/hình, đánh số và định dạng.
-   [ ] Xuất và kiểm tra bản PDF cuối.
-   [ ] Nộp trước hoặc trong ngày 20/12/2026.

------------------------------------------------------------------------

## 8. Việc tiếp theo cần thực hiện ngay

**Bắt đầu viết mục 2.1 -- Dữ liệu nghiên cứu và bài toán dự báo.**

Mục 2.1 cần làm rõ:

1.  Vai trò của MIMIC-IV trong nghiên cứu.
2.  Nguồn dữ liệu và trạng thái truy cập.
3.  Quần thể nghiên cứu và đơn vị phân tích.
4.  Định nghĩa bài toán dự báo theo thời điểm, cửa sổ quan sát và khoảng
    dự báo.
5.  Nhóm biến đầu vào chính.
6.  Các biến cố ứng viên để xây dựng nhãn diễn biến xấu.
7.  Nguyên tắc chia dữ liệu và phòng tránh leakage.
8.  Những tham số cần xác nhận sau khi kiểm tra dữ liệu thực tế.

Các giá trị chưa được xác minh phải được ghi là **dự kiến**, **ứng
viên** hoặc **chờ xác nhận sau dataset audit**, không trình bày như
quyết định cuối cùng.

------------------------------------------------------------------------

**Nguyên tắc xuyên suốt:** Hoàn thành đúng hạn bằng một báo cáo trung
thực, nhất quán và có thể kiểm chứng. Không đánh đổi độ tin cậy học
thuật để tạo ra kết quả thực nghiệm không có thật.
