# Chương 6: Triển khai và xây dựng sản phẩm: thay đổi so với bản draft

> Mục đích: ghi lại **đã đổi gì** khi chuyển từ draft Word sang LaTeX, để nhóm đối chiếu mà không phải đọc lại cả hai bản.
> Cột "Dự kiến" lấy từ bố cục chốt ở Giai đoạn 2. Cột "Đã đổi thực tế" điền khi chuyển xong từng mục (nhớ ghi số liệu cũ → mới và nguồn).

## Tổng quan chương

- Vị trí trong draft: _(điền)_
- Thay đổi về cấu trúc (thêm, bỏ, gộp, tách mục): _(điền)_
- Nội dung bị bỏ hẳn và lý do: _(điền)_

## Từng mục

| Mục | Hành động | Nguồn trong draft | Dự kiến đổi | Đã đổi thực tế | Trạng thái |
|---|---|---|---|---|---|
| Môi trường và công cụ phát triển | VIẾT LẠI | 5.1 | constraints.txt, check_env.py; Python máy demo 3.14 | _(điền)_ | chưa chuyển |
| Module thu nhận hình ảnh từ camera | VIẾT LẠI | 5.2 | app/capture.py | _(điền)_ | chưa chuyển |
| Module phát hiện người bằng YOLO | VIẾT LẠI | 5.3 | app/detector.py; docs/notes/S2.md | _(điền)_ | chưa chuyển |
| Module theo dõi đối tượng | VIẾT LẠI | 5.4 | app/tracker.py; lost_s 1,5, match_thresh 0,6, new_thresh 0,5 | _(điền)_ | chưa chuyển |
| Module nhận diện khuôn mặt | VIẾT LẠI | 5.5 | app/faces.py, naming.py, known.py; recheck_s 3 | _(điền)_ | chưa chuyển |
| Module xử lý luật và điều kiện cảnh báo | VIẾT LẠI | 5.6 | app/rules.py, rules_store.py | _(điền)_ | chưa chuyển |
| Module cảnh báo và lưu trữ sự kiện | VIẾT LẠI | 5.7 | app/alerting.py, events.py, retention.py; 1 bảng events 19 cột | _(điền)_ | chưa chuyển |
| Máy chủ API và giao diện web | VIẾT LẠI | 5.8 + 5.9 | app/server.py, faces_api.py, web/; không WebSocket, không preset | _(điền)_ | chưa chuyển |
| Công cụ đo và giám sát | MỚI | (không có) | app/metrics.py, sysmon.py, quality.py, signals.py; trang /dashboard chưa có giao diện | _(điền)_ | chưa chuyển |
| Tích hợp và kiểm thử tự động | VIẾT LẠI | 5.9 | Chạy lại pytest trên máy demo rồi ghi số | _(điền)_ | chưa chuyển |

## Số liệu và tên gọi đã đổi

| Nội dung | Draft ghi | Bản LaTeX ghi | Nguồn |
|---|---|---|---|
| _(điền khi gặp)_ | | | |

## Hình, bảng thay mới hoặc thêm

| Hình/bảng | Thay đổi | Nguồn |
|---|---|---|
| _(điền khi gặp)_ | | |

## Việc còn nghi ngờ hoặc chờ số liệu

- _(điền)_
