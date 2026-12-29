# Homework 1 - Seminar S1 (Nhóm 2, VitalDB)

Bài trình bày Seminar S1 môn **Time Series Analysis and Forecasting** về bài toán dự báo sớm tụt huyết áp trong phẫu thuật (`MAP < 65 mmHg`, tầm dự báo 5 phút) từ bộ dữ liệu VitalDB (Case 66, Case 1, Case 4).

## Thành viên nhóm
- Lương Văn Thái Tuấn - 11258665
- Nguyễn Thị Khánh Hoà - 11253156
- Đỗ Thành Chương - 11251670

## Cấu trúc thư mục
- `Slide_Nhom2_VitalDB.pptx`: file slide PowerPoint (kèm speaker notes).
- `Slide_Nhom2_VitalDB.pdf`: bản xuất PDF 8 trang.
- `Ghi_chu_thuyet_trinh_Nhom2.md`: lời nói theo từng slide và câu hỏi Q&A dự kiến.
- `eda_vitaldb.py`, `eda_vitaldb.ipynb`: mã khám phá dữ liệu và tạo nhãn `y_map_5m`, `y_ioh_5m`.
- `fig1_vitaldb.png`: biểu đồ MAP theo phút của 3 ca và đoạn phóng to Case 1.
- `data/`: dữ liệu mẫu VitalDB (`case_66.csv`, `case_1.csv`, `case_4.csv`).

## Cách chạy lại EDA
```bash
pip install numpy pandas matplotlib
python eda_vitaldb.py
```
