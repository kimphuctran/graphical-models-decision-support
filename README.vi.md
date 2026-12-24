# Machine Learning and Probabilistic Graphical Models for Decision Support Systems

[English](README.md) · [Français](README.fr.md) · [Nederlands](README.nl.md) · **Tiếng Việt**

Chủ biên · Kim Phuc Tran  
CRC Press · 2022

[Sách tại CRC Press](https://www.routledge.com/Machine-Learning-and-Probabilistic-Graphical-Models-for-Decision-Support/Tran/p/book/9781032039480) · [Mở thí nghiệm](https://kimphuctran.github.io/graphical-models-decision-support/?lang=vi) · [Mô hình Python](lab.py) · [Bài tập](EXERCISES.md) · [BibTeX](book.bib)

## Phép đo từ cảm biến thứ hai đáng giá bao nhiêu?

Cảm biến A đã báo động. Đôi khi cảm biến B sao chép kết quả của A. Trong những lần còn lại, với cùng trạng thái có lỗi hoặc không có lỗi, phép đo của B độc lập với A. Hãy tìm mức phí tối đa đáng trả cho thông tin mới.

[![Thí nghiệm với các thông số ban đầu](preview.webp)](https://kimphuctran.github.io/graphical-models-decision-support/?lang=vi)

Một phép đo độc lập có giá trị 2,134 đơn vị cho mỗi cảnh báo ban đầu. Nếu phép đo sau chỉ sao chép chính xác phép đo trước, giá trị thông tin bổ sung bằng 0.

So sánh giá trị của phép đo thứ hai với mức phí 0,50 đơn vị chi phí. Khi nào giá trị kỳ vọng của phép đo thấp hơn mức phí này?

## Tái lập ví dụ

[Tải bài thực hành](https://github.com/kimphuctran/graphical-models-decision-support/archive/refs/heads/master.zip), giải nén rồi mở cửa sổ dòng lệnh trong thư mục chứa `lab.py`. Dùng Python 3.10 trở lên. Mô hình chỉ sử dụng thư viện chuẩn.

```sh
python lab.py
python lab.py --csv results.csv
python -m unittest -v
python lab.py --help
```

Mở `index.html` để thực hành ngoại tuyến. Chọn **Ghim để so sánh**, di chuyển thanh trượt rồi so sánh các cột mới với vạch đen. Mục **Tái hiện cấu hình này bằng Python** cho biết lệnh tương ứng với thông số đã chọn. Tệp CSV giữ nguyên các kết quả chưa làm tròn.

Để tính lại mọi cấu hình và tạo lại `index.html`, chạy `python tools/build.py` tại thư mục gốc của kho mã. Chương trình đọc [thông tin sách](book.json) rồi chạy `lab.py` cho từng cấu hình.

## Thông tin sách

ISBN bản in 978-1-032-03948-0 · ISBN bản điện tử 978-1-003-18988-6 · [DOI 10.1201/9781003189886](https://doi.org/10.1201/9781003189886)

Tên tác giả hoặc chủ biên ở trên thuộc về cuốn sách. Bài thực hành độc lập này dùng dữ liệu mô phỏng, không trích nội dung hay kết quả nghiên cứu từ các chương sách.

[Tất cả bài thực hành](https://kimphuctran.github.io/book-labs/?lang=vi) · [Sách và kỷ yếu hội nghị](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)
