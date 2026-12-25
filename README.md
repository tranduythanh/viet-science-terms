# Viet Science Terms · Thuật ngữ khoa học Việt–Anh

Kho thuật ngữ mở, có ngữ cảnh và nguồn đối chiếu, dành cho bài giảng, video khoa học, bài viết, bản dịch và phần mềm. Đây là dự án cộng đồng, **không phải tiêu chuẩn quốc gia hay từ điển chính thức**.

## Bắt đầu

- [Tra cứu trên web](https://tranduythanh.github.io/viet-science-terms/) (GitHub Pages).
- Dữ liệu: [`docs/terms.json`](docs/terms.json). Mỗi mục có mã khái niệm, tên Anh–Việt, cách gọi khác, lĩnh vực, giải nghĩa do dự án soạn, nguồn đối chiếu và trạng thái review.
- Tra cứu offline: `python3 glossary.py lookup "standard deviation"`; tìm gần đúng: `python3 glossary.py search "phân phối"`; rà cách dùng dự kiến: `python3 glossary.py check my-script.md`.
- AI: dùng [`SKILL.md`](skills/viet-science-terms/SKILL.md), hoặc MCP local: `uv run --python 3.12 --with 'mcp==1.30.0' python mcp_server.py` (không cần API key; lần đầu tải SDK miễn phí). MCP chỉ đọc dữ liệu và nội dung người dùng chủ động truyền vào, không tự sửa file.
- `python3 -m unittest discover -s tests -v` để kiểm thử.

## Trạng thái và phạm vi

`proposed`: đề xuất, chưa được chuyên gia xác nhận; `reviewed`: đã có chứng cứ và review người thật được ghi lại; `disputed`: đang tranh luận. Không coi cách gọi khác là sai chỉ vì khác lựa chọn của dự án. Dữ liệu V0 ưu tiên xác suất, thống kê và toán; chưa phải bộ thuật ngữ đầy đủ.

## Bản quyền

Mã nguồn mới: MIT, xem [LICENSE](LICENSE). Nội dung tự biên soạn của kho: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), xem [DATA-LICENSE.md](DATA-LICENSE.md). Việc ghi nguồn không đồng nghĩa được phép sao chép. Tài liệu tham khảo vẫn thuộc chủ sở hữu tương ứng; không phân phối lại PDF, bản dịch sách hoặc dataset của bên thứ ba chưa rõ quyền. [Chính sách nguồn](SOURCES.md) và [cách đóng góp](CONTRIBUTING.md).
