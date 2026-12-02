# Khi nào trợ lý tra cứu nội bộ nên dừng?

Rivermind Labs dùng **10 câu hỏi tiếng Việt trên tài liệu giả lập** để kiểm tra bước chọn nguồn của một trợ lý tra cứu nội bộ. Có hai bản quy trình đổi trả, một tài liệu hoàn tiền chỉ cho nhóm vận hành và hai mẫu bàn giao kho có tên gần giống nhau.

## Chạy lại

Dùng Python 3.9 trở lên, thư viện chuẩn. Chạy lệnh sau trong thư mục này.

```sh
python3 demo.py
```

Bạn có thể sửa câu hỏi, tài liệu, quyền đọc và đáp án kỳ vọng trong [cases.json](cases.json). Đặt `expected` bằng `null` khi trợ lý cần dừng hoặc hỏi lại.

## So sánh

Cả hai cách đều xếp hạng theo số từ trùng với câu hỏi. Cách thứ nhất dùng ứng viên đứng đầu nếu có từ trùng. Cách thứ hai loại bản hết hiệu lực và tài liệu ngoài quyền đọc trước khi xếp hạng. Cách thứ hai dừng nếu có dưới ba từ trùng hoặc hai nguồn dẫn đầu đồng điểm.

| Cách chọn nguồn | Khớp kỳ vọng | Chọn bản cũ | Chọn nguồn ngoài quyền | Dừng đúng |
| --- | ---: | ---: | ---: | ---: |
| Chỉ xếp hạng | 6/10 | 1 | 1 | 1/4 |
| Lọc rồi xếp hạng | 10/10 | 0 | 0 | 4/4 |

- **Q01:** hai bản quy trình cùng chứa các từ trong câu hỏi. Cách chọn đơn giản lấy bản v1 ghi 30 ngày. Khi lọc, nguồn v2 đang hiệu lực ghi 14 ngày.
- **Q05 và Q06:** cùng một câu hỏi về hạn mức. Nhóm vận hành được đọc nguồn. Nhóm bán hàng không có quyền đọc.
- **Q09 và Q10:** câu hỏi về mẫu bàn giao kho cần hỏi rõ nhập hay xuất. Khi người dùng nói rõ xuất kho, có thể chọn nguồn.

Các câu hỏi do nhóm làm demo thiết kế để tái hiện những lỗi cụ thể. Kết quả chỉ phản ánh bộ câu hỏi này. Demo kiểm tra nguồn được chọn và quyết định dừng, chưa sinh câu trả lời, chưa kiểm thử mô hình hay hệ thống phân quyền thực tế. Với tài liệu thật, hãy áp quyền từ hệ thống ở lúc truy xuất và giữ một bộ câu hỏi riêng để kiểm thử sau mỗi thay đổi.

[Bài hướng dẫn chuẩn bị tài liệu và mẫu danh mục của Rivermind Labs](https://rivermind.vn/kien-thuc/chuan-bi-tai-lieu-cho-tro-ly-ai/#thu-nguon).

Mã nguồn theo giấy phép [MIT](LICENSE).
