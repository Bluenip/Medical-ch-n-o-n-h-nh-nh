# Ghi chú thuyết trình và Q&A - Nhóm 2 (VitalDB)

Đề tài: **Dự báo sớm tụt huyết áp trong phẫu thuật từ tín hiệu sinh học VitalDB**
Môn học: Time Series Analysis and Forecasting (Homework 1 - Seminar S1)

## Thành viên và phân vai (tổng khoảng 4 phút 25 giây)

| Thứ tự | Thành viên | MSSV | Slide phụ trách | Thời lượng dự kiến |
| --- | --- | --- | --- | --- |
| 1 | Lương Văn Thái Tuấn | 11258665 | Slide 1 - 3 | 1 phút 20 giây |
| 2 | Nguyễn Thị Khánh Hoà | 11253156 | Slide 4 - 5 | 1 phút 35 giây |
| 3 | Đỗ Thành Chương | 11251670 | Slide 6 - 8 | 1 phút 30 giây |

---

## Lời nói gợi ý theo từng slide

### Lương Văn Thái Tuấn (Slide 1 - 3)

**Slide 1 (khoảng 20 giây):**
Em chào thầy và các bạn. Hôm nay Nhóm 2 xin trình bày bài Homework 1, Seminar S1 về đề tài Medical VitalDB: dự báo sớm tụt huyết áp trong phẫu thuật từ tín hiệu sinh học. Nhóm em gồm 3 thành viên: em là Lương Văn Thái Tuấn, bạn Nguyễn Thị Khánh Hoà và bạn Đỗ Thành Chương. Em xin phép trình bày phần mở đầu và bối cảnh bài toán.

**Slide 2 (khoảng 15 giây):**
Bài trình bày gồm 5 phần chính: bài toán và ý nghĩa thực tế, một số nghiên cứu liên quan, dữ liệu VitalDB trên 3 ca mẫu 66, 1 và 4, định nghĩa đầu vào đầu ra cùng nhãn dự báo, và cuối cùng là hướng đánh giá và lộ trình tiếp theo.

**Slide 3 (khoảng 45 giây):**
Nhóm chọn hướng AI cho tín hiệu sinh học trong phòng mổ thay vì ảnh tĩnh như X-quang hay CT, vì VitalDB ghi liên tục diễn biến bệnh nhân theo thời gian. Tụt huyết áp trong mổ, tức MAP dưới 65 mmHg, được nghiên cứu của Salmasi 2017 trên 57.315 ca cho thấy có liên quan tới tổn thương thận cấp và cơ tim.

Người dùng trực tiếp là bác sĩ và điều dưỡng gây mê. Nếu được báo trước 5 phút, bác sĩ có thể truyền dịch, dùng vận mạch hoặc điều chỉnh thuốc mê. Trong thử nghiệm lâm sàng HYPE năm 2020, việc cảnh báo sớm đã giảm thời gian tụt huyết áp trung vị từ 32,7 phút xuống 8,0 phút mỗi ca. Tuy vậy, bỏ sót dễ gây biến chứng, còn báo giả nhiều lại gây nhờn cảnh báo. Sau đây bạn Khánh Hoà sẽ trình bày phần nghiên cứu liên quan và dữ liệu.

### Nguyễn Thị Khánh Hoà (Slide 4 - 5)

**Slide 4 (khoảng 45 giây):**
Nhóm khảo sát 3 nghiên cứu tiêu biểu. Hatib 2018 dùng sóng động mạch 100 Hz, đạt AUROC 0,97 trước 5 phút và 0,95 trước 15 phút. Kendale 2018 dùng thông tin bệnh án và thuốc cho mốc sau khởi mê 10 phút, đạt AUROC 0,74. Gần nhất với dữ liệu nhóm dùng là Lee S. 2021 trên 3.301 ca VitalDB, cũng dùng sóng 100 Hz và mạng học sâu, đạt AUROC 0,897 và MAE 7,76 mmHg trước 15 phút.

Điểm khác trong hướng của nhóm là hạ xuống dữ liệu nhẹ hơn gồm trung vị 1 phút của MAP, HR và SpO2, dùng các đặc trưng dễ giải thích như độ biến thiên delta MAP và độ lệch chuẩn 10 phút để so với baseline Naive, ARIMA, đồng thời đánh giá riêng vùng MAP từ 75 mmHg trở lên và số báo giả mỗi giờ.

**Slide 5 (khoảng 50 giây):**
Dữ liệu lấy từ VitalDB của Lee H.-C. năm 2022, tốc độ ghi khoảng 2 giây một mẫu. Trên 3 ca mẫu 66, 1 và 4, nhóm lọc 6,8% mẫu lỗi ngoài khoảng 20 đến 200 mmHg rồi lấy trung vị theo từng phút.

Ca 66 dài 2,6 giờ, trung vị MAP 85 mmHg, chỉ có 1 phút dưới 65 ở phút thứ 5. Ngược lại Ca 1 dài 3,2 giờ có tới 31 phút dưới 65, chiếm 18,1%. Ca 4 dài 5,8 giờ có 23 phút dưới 65, chiếm 7,0%. Sự chênh lệch lớn giữa các ca là lý do nhóm sẽ chia train và test theo từng ca mổ.

Ở hình dưới, nhìn vào Ca 1 quanh phút 148: lúc này MAP vẫn ở mức 95 mmHg, trông còn an toàn, nhưng đã bắt đầu giảm 6 mmHg so với phút trước, rồi tới phút 152 tụt xuống 62 mmHg. Đây là ví dụ cho thấy giá trị của việc dự báo trước 5 phút. Tiếp theo bạn Chương sẽ trình bày phần định nghĩa bài toán.

### Đỗ Thành Chương (Slide 6 - 8)

**Slide 6 (khoảng 45 giây):**
Tại cuối phút t, đầu vào chỉ lấy 10 phút quá khứ từ t-9 đến t của ba kênh MAP, HR và SpO2. Các khoảng khuyết nhỏ được điền tối đa 2 phút bằng ffill hướng quá khứ. Nhóm tính thêm delta MAP 1 phút, độ lệch chuẩn 10 phút và phần trăm giảm so với đỉnh 10 phút. Mọi dữ liệu từ t+1 trở đi tuyệt đối không dùng làm đầu vào.

Ở đầu ra tầm dự báo 5 phút, nhóm đặt song song hai bài toán: hồi quy dự đoán giá trị số thực `y_map_5m` tại phút t+5, và phân loại nhị phân `y_ioh_5m` bằng 1 nếu có ít nhất một phút trong 5 phút tới xuống dưới 65 mmHg. Trên 3 ca mẫu, gần một nửa cửa sổ dương tính (45 trên 97) tụt xuống rồi hồi phục trên 65 ở đúng phút t+5, nên chỉ hồi quy điểm cuối sẽ bỏ sót. Khi `y_ioh_5m` bật lên 1, bác sĩ gây mê kiểm tra đường đo và cân nhắc xử trí trong 1 đến 2 phút.

**Slide 7 (khoảng 35 giây):**
Về hướng đánh giá, mô hình Naive giữ nguyên giá trị hiện tại cho MAE từ 6,31 mmHg ở Ca 4 đến 14,08 mmHg ở Ca 1. Bài toán hồi quy dùng MAE và RMSE; bài toán phân loại dùng AUROC, AUPRC, độ nhạy và số báo động giả mỗi giờ vì dữ liệu mất cân bằng. Nhóm cũng tách riêng vùng MAP từ 75 mmHg trở lên, nơi khó đoán nhất bằng mắt thường. Trên 3 ca mẫu này chỉ có 11 cửa sổ dương tính ở vùng đó.

Để tránh rò rỉ dữ liệu, nhóm chia theo từng ca mổ, không xáo trộn ngẫu nhiên theo phút và chỉ fit scaler trên tập train. Các buổi S2 đến S6 nhóm sẽ mở rộng thêm ca, dựng ARIMA và học máy, rồi đánh giá tổng thể.

**Slide 8 (khoảng 10 giây):**
Phần trình bày của Nhóm 2 đến đây là kết thúc. Em cảm ơn thầy và các bạn đã lắng nghe, nhóm rất mong nhận được câu hỏi và góp ý ạ.

---

## Một số câu hỏi dự kiến (Q&A)

**1. Nhóm đang làm bài toán hồi quy hay phân loại?**
- **Chương trả lời:** Nhóm làm song song cả hai. `y_map_5m` là hồi quy giá trị MAP tại phút `t+5` (mmHg), còn `y_ioh_5m` là phân loại nhị phân 0/1 xem có phút nào trong `[t+1, t+5]` xuống dưới 65 mmHg hay không. Lý do là trong 97 cửa sổ dương tính ở Ca 1 và Ca 4, có 45 cửa sổ (46,4%) tụt rồi bật lên `>= 65` ngay tại phút `t+5`. Nếu chỉ hồi quy điểm `t+5`, bác sĩ sẽ không nhận được cảnh báo cho những đợt tụt ngắn đó.

**2. Đoạn code `df["MAP"].rolling(5).apply(lambda x: (x < 65).any()).shift(-5)` xử lý giá trị thiếu `NaN` thế nào?**
- **Chương trả lời:** Trong pandas, `rolling(5).apply(...)` mặc định đặt `min_periods=5`. Vì vậy nếu bất kỳ phút nào trong cửa sổ 5 phút tới bị `NaN`, kết quả trả về là `NaN` chứ không tự biến thành `0` hay `1`. Nhóm đã đối chiếu với vòng lặp kiểm tra từng phút từ `t+1` đến `t+5` trên cả 3 ca mẫu và được 0 sai khác.

**3. Tại sao trung vị MAP nhóm tính là 85 / 81 / 71, còn nếu cắt đầu cuối lại ra 84 / 79 / 71?**
- **Hoà trả lời:** Khi tính trên toàn bộ các phút hợp lệ, trung vị của Ca 66, 1, 4 lần lượt là 85,0, 81,0 và 71,0 mmHg. Nếu bỏ 10 phút hợp lệ đầu và cuối mỗi ca (`iloc[10:-10]`) để loại giai đoạn mới nối dây hoặc kết thúc mổ, kết quả ra đúng 84,0, 79,0 và 71,0 mmHg. Cả hai số đều được in ra trong `eda_vitaldb.py`.

**4. Vì sao Ca 66 có 1 phút `< 65` nhưng số cửa sổ dương tính `y_ioh_5m = 1` lại là `0/135`?**
- **Hoà trả lời:** Phút dưới 65 duy nhất của Ca 66 nằm ở `t = 5` (62 mmHg), tức phút hợp lệ đầu tiên của ca mổ, nên không có phút nào trước đó để tạo cửa sổ dự báo 5 phút tới. Ngoài ra ở phút 22 của Ca 66 có một đỉnh 195 mmHg, nên nếu dùng thống kê tích lũy kiểu `cummax` thô sẽ bị méo toàn bộ đoạn sau.

**5. Tại phút 148 của Ca 1, có dấu hiệu nào báo trước tụt áp mà không bị nhìn tương lai?**
- **Hoà trả lời:** Ở phút 148, `MAP` vẫn là 95 mmHg, `dMAP` là -6 mmHg (giảm từ 101 xuống 95) và độ lệch chuẩn 10 phút (`std_10m`) mới ở mức 4,1. Phải sang phút 149 - 151 độ dốc và `std_10m` mới tăng mạnh hơn (`dMAP = -12` ở phút 149, `std_10m = 12,1` ở phút 151). Vì vậy khi giải thích phút 148, nhóm chỉ nói tới tín hiệu sớm là bắt đầu giảm so với phút trước, không dùng biến động của phút 149 - 152.

**6. Vì sao phải chia train/val/test theo ca và không dùng `bfill`?**
- **Chương trả lời:** Các phút liền kề trong cùng một ca có tương quan rất cao. Nếu xáo trộn ngẫu nhiên theo phút, mô hình sẽ gần như thuộc lòng ca đó và điểm kiểm tra bị thổi phồng. Tương tự, `bfill` hay `rolling(..., center=True)` sẽ kéo thông tin tương lai ngược về phút `t`, nên nhóm chỉ dùng `ffill(limit=2)` hướng quá khứ và `rolling(10)` mặc định `center=False`.

**7. Tại sao chọn ngưỡng 65 mmHg và tách riêng vùng `MAP >= 75 mmHg`?**
- **Tuấn trả lời:** Ngưỡng `MAP < 65 mmHg` là mốc thường dùng trong gây mê hồi sức vì liên quan đến tổn thương thận cấp và cơ tim (Salmasi et al., 2017; Walsh et al., 2013 cũng ghi nhận nguy cơ tăng rõ khi tụt dưới 55 mmHg). Khi `MAP` đã ở vùng 66 - 70 mmHg, cảnh báo khá hiển nhiên; vùng `MAP >= 75 mmHg` mới là lúc khó nhận ra bằng mắt nhất. Trên 3 ca mẫu chỉ có 11 cửa sổ dương tính ở vùng này (4 ở Ca 1, 7 ở Ca 4).

**8. Các tài liệu nhóm tham khảo?**
- Walsh et al. (2013), *Anesthesiology* 119(3):507-515 (PMID: `23835589`) - 33.330 ca, `MAP < 55 mmHg` 1 - 5 phút: AKI OR 1,18, tổn thương cơ tim OR 1,30.
- Salmasi et al. (2017), *Anesthesiology* 126(1):47-65 (PMID: `27792044`) - 57.315 ca, `MAP < 65 mmHg` liên quan tổn thương thận và cơ tim.
- Hatib et al. (2018), *Anesthesiology* 129(4):663-674 (PMID: `29894315`) - sóng động mạch 100 Hz, AUROC 0,97 (5 phút) và 0,95 (15 phút).
- Kendale et al. (2018), *Anesthesiology* 129(4):675-688 (PMID: `30074930`) - 13.323 ca EHR và thuốc, GBM AUROC 0,74.
- Wijnberge et al. (2020), *JAMA* 323(11):1052-1060 (PMID: `32065827`) - thử nghiệm HYPE, giảm thời gian IOH trung vị từ 32,7 xuống 8,0 phút/ca (`p < 0,001`).
- Lee S. et al. (2021), *Br. J. Anaesth.* 126(4):808-817 (PMID: `33558051`) - 3.301 ca VitalDB sóng 100 Hz, AUROC 0,897 và MAE 7,76 mmHg (15 phút).
- Lee H.-C. et al. (2022), *Sci. Data* 9(1):279 (PMID: `35676300`) - bộ dữ liệu mở VitalDB (6.388 ca).
