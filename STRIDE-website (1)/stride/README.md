# STRIDE – Website bán giày sneaker

## Link nộp bài
- Thiết kế Stitch: (dán link sau khi chạy prompt ở mục 6)
- Thiết kế Figma: (dán link)
- Website deploy: (dán link Netlify / GitHub Pages)

## 1. Chủ đề
STRIDE là cửa hàng trực tuyến bán giày sneaker chính hãng, chia ba nhóm: chạy bộ, bóng rổ, lifestyle. Khách xem sản phẩm, lọc, tìm kiếm, thêm vào giỏ, tạo tài khoản và liên hệ cửa hàng.

## 2. Logo
`assets/logo.svg`: chữ S trắng uốn như một sải bước trên nền đen xanh, vạch xanh dương bên dưới là mặt đường.

## 3. Màu chủ đạo (lấy từ logo)
| Vai trò | Tên | Mã |
|---|---|---|
| Chủ đạo (chữ, nút, logo) | Đen xanh Ink | #111827 |
| Điểm nhấn (liên kết, nhãn, vạch logo) | Xanh dương | #2563EB |
| Nền khối | Xám nhạt | #F3F4F6 |
| Nền trang | Trắng xám | #F9FAFB |

Lý do: đen, trắng, xám kèm một màu xanh dương duy nhất cho cảm giác đơn giản, hiện đại, sạch sẽ, để sản phẩm là tâm điểm. Font: Unbounded (tiêu đề) + Manrope (nội dung).

## 4. Danh mục trang (10 trang)
1. `index.html` Trang chủ  2. `san-pham.html` Danh sách sản phẩm  3. `chi-tiet.html?id=` Chi tiết sản phẩm  4. `gio-hang.html` Giỏ hàng  5. `thanh-toan.html` Thanh toán  6. `don-hang.html` Đơn hàng của tôi  7. `dang-nhap.html` Đăng nhập / Đăng ký  8. `lien-he.html` Liên hệ  9. `tai-khoan.html` Tài khoản (hồ sơ, sổ địa chỉ, mật khẩu, điểm thưởng)  10. `quan-tri.html` Quản trị (admin)

### Chức năng (giống sàn thương mại điện tử)
- Tìm kiếm có gợi ý ngay khi gõ; yêu thích (♥); biểu tượng giỏ hàng có số lượng.
- Trang chủ: slider tự chạy, danh mục nhanh, lưu mã giảm giá, flash sale có đồng hồ đếm ngược và thanh "đã bán", sản phẩm nổi bật, bán chạy (xếp hạng), "Xem thêm".
- Danh sách: lọc theo danh mục, khoảng giá, đánh giá, size, giảm giá; sắp xếp; phân trang; trang yêu thích.
- Chi tiết: ảnh và ảnh nhỏ, chọn size, số lượng, Thêm vào giỏ, Mua ngay, mô tả, bảng size, đánh giá (gửi đánh giá mới), sản phẩm liên quan.
- Giỏ hàng: chọn từng món, tăng giảm, xóa, mã giảm giá (STRIDE10, GIAM50K, FREESHIP), tính phí vận chuyển.
- Thanh toán: địa chỉ có kiểm tra, vận chuyển tiêu chuẩn/hỏa tốc, COD/chuyển khoản/ví, tóm tắt đơn.
- Đơn hàng: tiến trình Đang xử lý → Đang giao → Hoàn thành (mô phỏng theo thời gian), hủy đơn, mua lại.
- Nâng cao: so sánh tối đa 3 sản phẩm; giỏ hàng nhanh (ngăn kéo) khi thêm sản phẩm; gợi ý size theo chiều dài chân; size hết hàng bị khóa; "Đã xem gần đây"; lịch sử tìm kiếm và từ khóa hot; chat hỗ trợ tự động (hỏi đổi trả, ship, mã giảm giá, tra cứu mã đơn ST...); hóa đơn xem và in được.
- Tài khoản: sửa hồ sơ, sổ địa chỉ (đặt mặc định, tự điền khi thanh toán), đổi mật khẩu, điểm thưởng (mua 10.000₫ được 1 điểm, 1 điểm giảm 100₫, điểm danh +5 điểm mỗi ngày, hạng Đồng/Bạc/Vàng, dùng điểm khi thanh toán).
- Quản trị: đăng nhập `admin@stride.vn` / `admin123`. Có thống kê doanh thu 7 ngày, đổi trạng thái đơn, thêm/sửa/xóa sản phẩm, danh sách người dùng, nút "Tạo dữ liệu mẫu".
- Tài khoản: đăng ký, đăng nhập, đăng xuất (dữ liệu lưu localStorage của trình duyệt, chỉ để demo, không có server).

## 5. Chi tiết trang chủ
- **Header**: logo – thanh tìm kiếm – Đăng nhập/Đăng ký – menu (Trang chủ, Sản phẩm, Liên hệ, Tài khoản).
- **Main**: banner hero 3D (giày xoay theo chuột, vòng sáng) – 3 cam kết – Sản phẩm nổi bật – banner khuyến mãi – Sản phẩm bán chạy (xếp hạng #1–#4) – đăng ký nhận mã giảm giá.
- **Footer**: logo + giới thiệu, Mua sắm, Hỗ trợ, Liên hệ (địa chỉ, hotline, email, giờ mở cửa), bản quyền.
- **Dữ liệu**: `assets/data.js` (12 sản phẩm, voucher, đánh giá mẫu). Logic: `assets/app.js`.
- **Hiệu ứng 3D**: card nghiêng theo chuột, giày nổi, vòng sáng xoay (CSS perspective/transform), tắt khi người dùng bật giảm chuyển động.

## 6. Prompt dán vào Stitch / Figma Make
> Design a modern 3D-style e-commerce website "STRIDE", an authentic sneaker store (running, basketball, lifestyle). Language: Vietnamese. Style: simple, clean, modern, light background, minimal color. Logo: rounded square ink #111827 with a white "S" shaped like a stride and a blue #2563EB ground line. Palette: ink #111827, blue #2563EB, gray #F3F4F6, white. No neon or gradients. Fonts: Unbounded headings, Manrope body. Pages: Home, Products (filter chips + search), Login/Register (tabs), Contact. Home: sticky header (logo, search bar, Login/Register buttons, menu) → light-gray hero "Bước xa hơn mỗi ngày." with a floating 3D sneaker over soft rings, stats row → 3 trust cards → "Sản phẩm nổi bật" 4 tilted product cards (image, category, name, price, "Thêm vào giỏ") → ink promo banner "Giảm đến 21% cho dòng Pulse" → "Sản phẩm bán chạy" with rank badges #1–#4 → email signup → dark footer with 4 columns (brand, shopping, support, contact: 123 Nguyễn Huệ, Quận 1, TP.HCM, 1900 6868, hello@stride.vn). Rounded 24px cards, soft gray shadows, white header, depth and perspective on cards.

## 7. Chạy và deploy
- Mở `index.html` trực tiếp, hoặc `npx serve`.
- Sửa giao diện: `npm i && npm run build:css` (Tailwind 3 biên dịch vào `assets/tailwind.css`). `python3 build.py` sinh lại 4 trang HTML.
- Deploy: kéo thả cả thư mục lên app.netlify.com/drop, hoặc đẩy lên GitHub rồi bật Pages.
