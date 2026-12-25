# Viet Science Terms · Thuật ngữ khoa học Việt–Anh

Đây là những cách dịch tiếng Việt do Trần Duy Thanh và cộng đồng dự án đề xuất, lựa chọn theo ngữ cảnh. Ai thấy phù hợp có thể sử dụng, điều chỉnh hoặc góp ý. Kho dành cho bài giảng, video khoa học, bài viết, bản dịch và phần mềm; **không phải tiêu chuẩn quốc gia hay từ điển chính thức**.

## Bắt đầu

- [Tra cứu trên web](https://tranduythanh.github.io/viet-science-terms/) (GitHub Pages).
- Dữ liệu: [`docs/terms.json`](docs/terms.json). Mỗi mục có mã, tên Anh–Việt, lĩnh vực, nguồn và trạng thái review; giải nghĩa do dự án tự soạn nếu có. Mục DLBOOKVN có trường riêng lưu nhãn nguyên gốc và vị trí nguồn.
- Tra cứu offline: `python3 glossary.py lookup "standard deviation"`; tìm gần đúng: `python3 glossary.py search "phân phối"`; rà cách dùng dự kiến: `python3 glossary.py check my-script.md`.
- AI: dùng [`SKILL.md`](skills/viet-science-terms/SKILL.md), hoặc MCP local: `uv run --python 3.12 --with 'mcp==1.30.0' python mcp_server.py` (không cần API key; lần đầu tải SDK miễn phí). MCP chỉ đọc dữ liệu và nội dung người dùng chủ động truyền vào, không tự sửa file.
- `python3 -m unittest discover -s tests -v` để kiểm thử.

## Trạng thái và phạm vi

`proposed`: đề xuất, chưa được chuyên gia xác nhận; `reviewed`: đã có chứng cứ và review người thật được ghi lại; `disputed`: đang tranh luận. Không coi cách gọi khác là sai chỉ vì khác lựa chọn của dự án. Dữ liệu V0.3 có 720 mục, gồm đủ 622 nhãn thuật ngữ Anh–Việt từ [DLBOOKVN](https://dlbookvn.gitlab.io/glossary/) (nhóm dịch, ghi công theo nguồn), và các thuật ngữ tự biên soạn khác. 146 mục có giải nghĩa độc lập; mục chỉ có nhãn dẫn nguồn thay vì giả tạo giải nghĩa. Cách gọi trùng hoặc khác nghĩa được giữ để người dùng chọn theo ngữ cảnh. Xem [nguồn và tình trạng quyền](SOURCES.md). Mục historical_reference đã đối chiếu từng thuật ngữ với từ điển 1976; không phải nguyên văn dữ liệu từ điển.

## Bản quyền

Mã nguồn mới: MIT, xem [LICENSE](LICENSE). Nội dung tự biên soạn của kho (không gồm danh mục nguồn DLBOOKVN): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), xem [DATA-LICENSE.md](DATA-LICENSE.md). Việc ghi nguồn không đồng nghĩa được phép sao chép. Tài liệu tham khảo vẫn thuộc chủ sở hữu tương ứng; không phân phối lại PDF, bản dịch sách hoặc dataset của bên thứ ba chưa rõ quyền. [Chính sách nguồn](SOURCES.md) và [cách đóng góp](CONTRIBUTING.md).

[Xem chính sách bản quyền](COPYRIGHT-POLICY.md).
