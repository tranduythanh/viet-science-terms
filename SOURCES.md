# Source and license register

| Source | Intended use | Redistribution status |
|---|---|---|
| [vietnamese-uniglossary](https://github.com/tranduythanh/vietnamese-uniglossary), historical LaTeX entries before the dictionary import (commit `b8431f2`) | Check a small set of commonplace short technical labels already in use | Repository has MIT license. Copyright (c) 2022 Trần Duy Thanh; provenance of the entire compilation is not established; do not import the bulk collection. Retain its original copyright/licensing notice when incorporating licensed expression. |
| *Từ điển Toán học Anh–Việt*, NXB Khoa học và Kỹ thuật, in lần 2 (1976), 451 trang. [Thư viện Đại học Phú Yên – mục lục](https://lib.pyu.edu.vn/TraCuuTaiLieuSo2XemChiTiet.aspx?Id=1045) | Ưu tiên đối chiếu cách dùng toán học tiếng Việt theo từng khái niệm, cùng nguồn hiện hành | **Chỉ tham khảo**, không phân phối lại PDF hay JSON 14.733 mục từ bản trích xuất. Giấy phép nguồn chưa được xác minh. |
| [R documentation](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/Normal.html), [NIST statistical handbook](https://www.itl.nist.gov/div898/handbook/) | Check conceptual accuracy; cite URLs | No text, images, tables or whole glossaries copied; definitions written independently. Links do not imply endorsement. |
| [Open Agent Glossary](https://github.com/davidjadczyk/open-agent-glossary) | Architectural inspiration only | No code or data copied. |

V0 is not a migration of the old git history. It contains only a deliberately small set of ordinary technical labels, manually selected for relevant topics, and fresh explanatory text. No source PDFs, bibliography dump, private scripts, API keys, or unreviewed mass imports. A `reference` is evidence for a concept rather than a license grant. A `legacy_match` records that the same common label was found in the earlier glossary, not that it is an official Vietnamese standard.

Before accepting any external dataset: identify the rights holder, verify the exact license for that asset and version, check attribution/derivative/commercial/database terms, keep evidence and separate incompatible material. If unclear, do not import; use links and original explanations only. Report potential copyright problems via a GitHub issue without posting the disputed material. Maintainers can restrict/remove disputed content; deletion alone may not remove existing clones or history.

Additional concept references: [Penn State STAT 414, lesson 20](https://online.stat.psu.edu/stat414/Lesson20) and [statsmodels P–P plot documentation](https://www.statsmodels.org/stable/generated/statsmodels.graphics.gofplots.ProbPlot.ppplot.html). The linked English references are conceptual references, not independent endorsement of the proposed Vietnamese labels.

Optional MCP dependency: [official MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk), MIT. No dependency code is vendored.

For mathematical terminology, consult the 1976 dictionary as a high-priority historical reference, then check contemporary usage and the mathematical definition. Record edition/page for each genuinely consulted term, not a blanket claim of approval. Do not label its translations as a legally mandated or official standard. Age alone does not establish public-domain status.

## V0.1
Nhóm thuật ngữ được chọn theo nội dung toán cơ bản cần giảng dạy, không theo danh sách hay trật tự trong sách. Chỉ xác minh từng mục ở các trang PDF ghi trong historical_reference; không lưu nguyên dòng mục từ, nghĩa phụ, định nghĩa hoặc bộ sưu tập của sách. reference là tài liệu kiểm chứng nội hàm khoa học. Nhãn tiếng Việt là lựa chọn của dự án, không phải chuẩn bắt buộc. Xem [COPYRIGHT-POLICY.md](COPYRIGHT-POLICY.md).

## V0.2 — thuật ngữ đã dùng
- [Glossary blog Trần Duy Thanh](https://nzqirc.xyz/glossary/): chọn các khái niệm đã được dùng/giải thích trong blog, viết lại giải nghĩa và giữ lựa chọn thuật ngữ hiện có. Không sao chép văn bản bài viết. Các trường `usage_reference` chỉ ghi bằng chứng cách gọi.
- [Phụ lục DLBOOKVN](https://dlbookvn.gitlab.io/glossary/): dự án dịch phi lợi nhuận có nhiều tác giả, Trần Duy Thanh là đồng sáng lập. Danh mục gốc công bố tại website lưu trữ; repo nguồn GitLab `dlbookvn/dlbookvn.gitlab.io`. Chọn riêng một số thuật ngữ thông dụng phục vụ nhu cầu học máy, đối chiếu nhãn Anh–Việt; không nhập toàn bộ CSV, không sao chép chú giải hay nội dung dịch của nhóm. Giấy phép MIT trong README chỉ rõ tác giả theme, không xác lập giấy phép cho toàn bộ phụ lục. Việc tái phân phối cả danh mục cần xác nhận quyền của các bên. [Nguyên tác Deep Learning](https://www.deeplearningbook.org/) dùng tham khảo nội hàm, không sao chép văn bản.
