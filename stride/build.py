import os
R=os.path.dirname(os.path.abspath(__file__))
A=os.path.join(R,'assets')

# ---------- LOGO ----------
logo='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="STRIDE">
<rect width="64" height="64" rx="18" fill="#111827"/>
<path d="M44 20c-3-4-9-6-15-5-6 1-9 5-8 9 1 5 7 6 13 8 6 2 8 4 7 7-1 4-7 5-12 3-3-1-5-3-6-5" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>
<path d="M12 50h40" stroke="#2563EB" stroke-width="4" stroke-linecap="round"/>
</svg>'''
open(A+'/logo.svg','w').write(logo)

# ---------- SHOES ----------
def shoe(body,accent,sole='#F5F3FF',lace='#FFFFFF'):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 240">
<ellipse cx="205" cy="214" rx="170" ry="12" fill="#000" opacity=".18"/>
<path d="M18 176 Q18 205 52 205 L350 205 Q388 205 388 182 L388 170 L18 170Z" fill="{sole}" stroke="#D1D5DB" stroke-width="2"/>
<path d="M18 176h370v8H18z" fill="{accent}"/>
<path d="M40 172 L38 118 Q38 98 62 96 L128 90 Q150 66 180 78 L218 118 Q262 132 330 148 Q388 160 388 172Z" fill="{body}"/>
<path d="M38 118 Q38 98 62 96 L128 90 L124 128 L40 132Z" fill="{accent}" opacity=".85"/>
<path d="M150 118 L205 104 M164 134 L220 120 M178 150 L236 136" stroke="{lace}" stroke-width="7" stroke-linecap="round"/>
<path d="M250 140 Q300 150 340 150 Q300 170 232 160Z" fill="{accent}"/>
<path d="M62 96 Q70 70 100 74 L128 90" fill="none" stroke="{lace}" stroke-width="4" opacity=".6"/>
</svg>'''
shoes={'s1':('#111827','#E5E7EB'),'s2':('#2563EB','#FFFFFF'),'s3':('#4B5563','#D1D5DB'),
       's4':('#F3F4F6','#2563EB'),'s5':('#E5E7EB','#111827'),'s6':('#1E3A8A','#F3F4F6'),
       's7':('#FFFFFF','#2563EB'),'s8':('#9CA3AF','#111827'),'s9':('#D1D5DB','#2563EB'),'s10':('#FFFFFF','#111827'),'s11':('#111827','#2563EB'),'s12':('#60A5FA','#FFFFFF')}
for k,(b,a) in shoes.items():
    open(f'{A}/{k}.svg','w').write(shoe(b,a,'#FFFFFF',lace=('#FFFFFF' if b in ('#111827','#2563EB','#4B5563','#1E3A8A','#9CA3AF','#60A5FA') else '#6B7280')))


def page(title,pg,body):
    nav=[('index.html','Trang chủ','home'),('san-pham.html','Sản phẩm','products'),('index.html#flash','Flash sale','x'),('don-hang.html','Đơn hàng','orders'),('lien-he.html','Liên hệ','contact')]
    links=''.join(f'<a href="{h}" class="rounded-full px-4 py-2 text-sm font-semibold transition hover:bg-gray-100 {"bg-ink text-white hover:bg-ink" if k==pg else "text-gray-700"}">{t}</a>' for h,t,k in nav)
    ic='width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
    return f"""<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | STRIDE</title><meta name="description" content="STRIDE - cửa hàng giày sneaker chạy bộ, bóng rổ và lifestyle.">
<link rel="icon" href="assets/logo.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@500;700;900&family=Manrope:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/tailwind.css"><link rel="stylesheet" href="assets/style.css"></head>
<body class="bg-mist font-sans text-ink antialiased" data-page="{pg}">
<div class="bg-ink py-1.5 text-center text-xs text-white">Miễn phí vận chuyển đơn từ 1.500.000₫ · Đổi trả trong 30 ngày · Mã <b>STRIDE10</b> giảm 10%</div>
<header class="sticky top-0 z-50 border-b border-gray-200 bg-white/95 backdrop-blur">
<div class="mx-auto flex max-w-7xl items-center gap-3 px-4 py-3">
<a href="index.html" class="flex items-center gap-2" aria-label="STRIDE trang chủ"><img src="assets/logo.svg" alt="" class="h-10 w-10"><span class="font-display text-xl font-bold tracking-wide">STRIDE</span></a>
<form class="relative mx-auto hidden max-w-xl flex-1 md:block" role="search" id="searchForm" autocomplete="off"><label class="sr-only" for="q">Tìm kiếm</label>
<div class="flex rounded-full bg-gray-100 ring-1 ring-gray-200 focus-within:ring-2 focus-within:ring-brand"><input id="q" type="search" placeholder="Tìm giày chạy bộ, bóng rổ, lifestyle…" class="w-full bg-transparent px-5 py-2.5 text-sm placeholder:text-gray-400 focus:outline-none"><button class="px-4 text-gray-500" aria-label="Tìm"><svg {ic}><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg></button></div>
<ul id="sug" class="absolute left-0 right-0 top-12 hidden overflow-hidden rounded-2xl bg-white py-2 shadow-xl ring-1 ring-gray-200"></ul></form>
<div class="ml-auto flex items-center gap-1 md:ml-0">
<a href="san-pham.html?wish=1" class="relative rounded-full p-2.5 hover:bg-gray-100" aria-label="Yêu thích"><svg {ic}><path d="M20.8 5.6a5.5 5.5 0 0 0-7.8 0L12 6.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1L12 22l7.8-7.6 1-1a5.5 5.5 0 0 0 0-7.8z"/></svg><span id="wishCount" class="badge hidden">0</span></a>
<a href="gio-hang.html" class="relative rounded-full p-2.5 hover:bg-gray-100" aria-label="Giỏ hàng"><svg {ic}><circle cx="9" cy="21" r="1"/><circle cx="20" cy="21" r="1"/><path d="M1 1h4l2.7 13.4a2 2 0 0 0 2 1.6h9.7a2 2 0 0 0 2-1.6L23 6H6"/></svg><span id="cartCount" class="badge hidden">0</span></a>
<div id="acct" class="flex items-center gap-2"></div>
<button id="menuBtn" class="rounded-full p-2 md:hidden" aria-label="Mở menu" aria-expanded="false"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button></div></div>
<nav id="menu" class="hidden border-t border-gray-100 md:block" aria-label="Menu chính"><div class="mx-auto flex max-w-7xl flex-col gap-1 px-4 py-2 md:flex-row md:justify-center">{links}
<form class="mt-2 md:hidden" onsubmit="location.href='san-pham.html?q='+encodeURIComponent(this.m.value);return false"><input name="m" type="search" placeholder="Tìm giày…" class="w-full rounded-full bg-gray-100 px-5 py-2.5 text-sm"></form></div></nav>
</header>
<main>{body}</main>
<footer class="mt-24 bg-ink text-white/80"><div class="mx-auto grid max-w-7xl gap-10 px-4 py-14 md:grid-cols-4">
<div><div class="flex items-center gap-2"><img src="assets/logo.svg" alt="" class="h-10 w-10"><span class="font-display text-xl font-bold text-white">STRIDE</span></div>
<p class="mt-4 text-sm leading-relaxed">Giày sneaker chính hãng cho người chạy bộ, dân bóng rổ và phong cách đường phố.</p></div>
<div><h4 class="font-display text-sm text-white">Mua sắm</h4><ul class="mt-4 space-y-2 text-sm"><li><a class="hover:text-white" href="san-pham.html">Tất cả sản phẩm</a></li><li><a class="hover:text-white" href="san-pham.html?cat=Chạy bộ">Giày chạy bộ</a></li><li><a class="hover:text-white" href="san-pham.html?cat=Bóng rổ">Giày bóng rổ</a></li><li><a class="hover:text-white" href="san-pham.html?cat=Lifestyle">Lifestyle</a></li></ul></div>
<div><h4 class="font-display text-sm text-white">Hỗ trợ</h4><ul class="mt-4 space-y-2 text-sm"><li><a class="hover:text-white" href="don-hang.html">Theo dõi đơn hàng</a></li><li>Đổi trả trong 30 ngày</li><li>Bảo hành 6 tháng</li><li><a class="hover:text-white" href="lien-he.html">Liên hệ</a></li></ul></div>
<div><h4 class="font-display text-sm text-white">Liên hệ</h4><ul class="mt-4 space-y-2 text-sm"><li>123 Nguyễn Huệ, Quận 1, TP.HCM</li><li>Hotline: 1900 6868</li><li>hello@stride.vn</li><li>8:00 – 21:30 mỗi ngày</li></ul></div></div>
<div class="border-t border-white/10 py-5 text-center text-xs">© 2026 STRIDE. Bài tập thiết kế web – HTML, CSS và Tailwind.</div></footer>
<button id="toTop" class="fixed bottom-6 right-6 z-40 hidden h-12 w-12 place-items-center rounded-full bg-ink text-white shadow-xl hover:bg-brand" aria-label="Lên đầu trang"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="m6 15 6-6 6 6"/></svg></button>
<div id="modal" class="fixed inset-0 z-[70] hidden place-items-center bg-black/50 p-4" role="dialog" aria-modal="true"><div id="modalBox" class="w-full max-w-md rounded-3xl bg-white p-6 shadow-2xl"></div></div>
<div id="toast" class="pointer-events-none fixed bottom-24 left-1/2 z-[80] -translate-x-1/2 translate-y-20 rounded-full bg-ink px-6 py-3 text-sm font-bold text-white opacity-0 shadow-2xl transition duration-300" role="status"></div>
<script src="assets/data.js"></script><script src="assets/app.js"></script></body></html>"""

inp='class="field"'
pages={}
pages['index.html']=('Trang chủ','home','''
<section class="mx-auto mt-4 max-w-7xl px-4"><div id="slider" class="relative overflow-hidden rounded-[2rem] bg-gray-100" aria-roledescription="carousel"></div></section>
<section class="mx-auto mt-6 max-w-7xl px-4"><div class="grid grid-cols-3 gap-3 sm:grid-cols-6" id="cats"></div></section>
<section class="mx-auto mt-10 max-w-7xl px-4"><h2 class="text-xl font-bold">Mã giảm giá cho bạn</h2><div class="mt-4 grid gap-3 md:grid-cols-3" id="vouchers"></div></section>
<section id="flash" class="mx-auto mt-12 max-w-7xl px-4"><div class="rounded-[2rem] bg-ink p-5 text-white sm:p-8">
<div class="flex flex-wrap items-center gap-4"><h2 class="font-display text-2xl font-bold">Flash sale</h2><div class="flex items-center gap-1.5" id="countdown" aria-label="Thời gian còn lại"></div><a href="san-pham.html?sale=1" class="ml-auto text-sm font-bold underline-offset-4 hover:underline">Xem tất cả</a></div>
<div id="flashGrid" class="mt-6 grid gap-4 sm:grid-cols-2 lg:grid-cols-4"></div></div></section>
<section class="mx-auto mt-14 max-w-7xl px-4"><div class="flex items-end justify-between"><h2 class="font-display text-2xl font-bold">Sản phẩm nổi bật</h2><a href="san-pham.html?sort=new" class="text-sm font-bold text-brand hover:underline">Xem tất cả</a></div><div id="featGrid" class="mt-6 grid grid-cols-2 gap-4 lg:grid-cols-4"></div></section>
<section class="mx-auto mt-14 max-w-7xl px-4"><div class="banner3d relative overflow-hidden rounded-[2rem] bg-ink p-8 text-white sm:p-14"><div class="relative z-10 max-w-md"><h2 class="font-display text-3xl font-black sm:text-4xl">Đăng ký thành viên, nhận ngay 50.000₫</h2><p class="mt-3 text-gray-300">Dùng mã GIAM50K cho đơn từ 1.000.000₫.</p><a href="dang-nhap.html#dang-ky" class="mt-6 inline-block rounded-full bg-white px-6 py-3 font-bold text-ink">Tạo tài khoản</a></div><img src="assets/s2.svg" alt="" class="float absolute -right-6 bottom-0 w-3/5 max-w-md opacity-90 sm:right-8"></div></section>
<section class="mx-auto mt-14 max-w-7xl px-4"><h2 class="font-display text-2xl font-bold">Sản phẩm bán chạy</h2><div id="bestGrid" class="mt-6 grid grid-cols-2 gap-4 lg:grid-cols-4"></div></section>
<section class="mx-auto mt-14 max-w-7xl px-4"><h2 class="font-display text-2xl font-bold">Gợi ý hôm nay</h2><div id="moreGrid" class="mt-6 grid grid-cols-2 gap-4 lg:grid-cols-4"></div><div class="mt-8 text-center"><button id="moreBtn" class="rounded-full bg-white px-8 py-3 font-bold ring-1 ring-gray-300 hover:bg-gray-100">Xem thêm</button></div></section>
<section id="recentBox" class="mx-auto mt-14 hidden max-w-7xl px-4"><h2 class="font-display text-2xl font-bold">Đã xem gần đây</h2><div id="recentGrid" class="mt-6 grid grid-cols-2 gap-4 lg:grid-cols-4"></div></section>
<section class="mx-auto mt-16 max-w-3xl px-4 text-center"><h2 class="font-display text-2xl font-bold">Nhận tin khuyến mãi mới nhất</h2><form class="mt-6 flex flex-col gap-3 sm:flex-row" onsubmit="event.preventDefault();toast('Đã đăng ký nhận tin');this.reset()"><label class="sr-only" for="em">Email</label><input id="em" type="email" required placeholder="Email của bạn" class="field flex-1 !rounded-full"><button class="rounded-full bg-brand px-7 py-3.5 font-bold text-white hover:bg-ink">Đăng ký</button></form></section>''')

pages['san-pham.html']=('Sản phẩm','products','''
<section class="bg-gray-100 py-10"><div class="mx-auto max-w-7xl px-4"><h1 id="listTitle" class="font-display text-3xl font-black">Tất cả sản phẩm</h1><p id="listSub" class="mt-1 text-gray-600"></p></div></section>
<section class="mx-auto mt-8 grid max-w-7xl gap-8 px-4 lg:grid-cols-[250px_1fr]">
<aside><button id="fToggle" class="mb-3 w-full rounded-full bg-white py-2.5 text-sm font-bold ring-1 ring-gray-300 lg:hidden">Bộ lọc</button>
<form id="filters" class="hidden space-y-6 rounded-3xl bg-white p-5 ring-1 ring-gray-200 lg:block">
<fieldset><legend class="font-bold">Danh mục</legend><div class="mt-2 space-y-1.5 text-sm" id="fCat"></div></fieldset>
<fieldset><legend class="font-bold">Khoảng giá (₫)</legend><div class="mt-2 flex items-center gap-2"><input id="pMin" type="number" min="0" step="100000" placeholder="Từ" class="field !py-2 text-sm"><span>–</span><input id="pMax" type="number" min="0" step="100000" placeholder="Đến" class="field !py-2 text-sm"></div></fieldset>
<fieldset><legend class="font-bold">Đánh giá</legend><div class="mt-2 space-y-1.5 text-sm" id="fRate"></div></fieldset>
<fieldset><legend class="font-bold">Size</legend><div class="mt-2 flex flex-wrap gap-2" id="fSize"></div></fieldset>
<label class="flex items-center gap-2 text-sm font-semibold"><input type="checkbox" id="fSale" class="h-4 w-4 accent-blue-600"> Đang giảm giá</label>
<button type="button" id="fReset" class="w-full rounded-full py-2 text-sm font-bold ring-1 ring-gray-300 hover:bg-gray-100">Xóa bộ lọc</button></form></aside>
<div><div class="flex flex-wrap items-center justify-between gap-3"><p id="count" class="text-sm text-gray-600"></p><div class="flex items-center gap-2"><label for="sort" class="text-sm font-semibold">Sắp xếp</label><select id="sort" class="rounded-full bg-white px-4 py-2 text-sm ring-1 ring-gray-300"><option value="pop">Phổ biến</option><option value="new">Mới nhất</option><option value="sold">Bán chạy</option><option value="asc">Giá thấp đến cao</option><option value="desc">Giá cao đến thấp</option></select></div></div>
<div id="grid" class="mt-5 grid grid-cols-2 gap-4 xl:grid-cols-3"></div><p id="empty" class="mt-10 hidden text-center text-gray-500">Không có sản phẩm nào khớp. Thử bỏ bớt bộ lọc.</p>
<nav id="pager" class="mt-8 flex flex-wrap justify-center gap-2" aria-label="Phân trang"></nav></div></section>''')

pages['chi-tiet.html']=('Chi tiết sản phẩm','detail','''
<section class="mx-auto mt-6 max-w-7xl px-4"><nav class="text-sm text-gray-500" id="crumb" aria-label="Breadcrumb"></nav><div id="detail" class="mt-5"></div></section>
<section class="mx-auto mt-14 max-w-7xl px-4"><div class="rounded-3xl bg-white p-6 ring-1 ring-gray-200"><div class="flex gap-2 border-b border-gray-200" role="tablist"><button class="dtab on" data-t="desc">Mô tả</button><button class="dtab" data-t="rev">Đánh giá</button><button class="dtab" data-t="size">Bảng size</button></div><div id="tabBody" class="pt-6"></div></div></section>
<section class="mx-auto mt-14 max-w-7xl px-4"><h2 class="font-display text-2xl font-bold">Có thể bạn cũng thích</h2><div id="related" class="mt-6 grid grid-cols-2 gap-4 lg:grid-cols-4"></div></section>
<section id="recentBox" class="mx-auto mt-14 hidden max-w-7xl px-4"><h2 class="font-display text-2xl font-bold">Đã xem gần đây</h2><div id="recentGrid" class="mt-6 grid grid-cols-2 gap-4 lg:grid-cols-4"></div></section>''')

pages['tai-khoan.html']=('Tài khoản của tôi','account','''
<section class="mx-auto mt-8 max-w-4xl px-4"><h1 class="font-display text-3xl font-black">Tài khoản của tôi</h1><div id="acBox" class="mt-6"></div></section>''')
pages['quan-tri.html']=('Quản trị','admin','''
<section class="mx-auto mt-8 max-w-6xl px-4"><h1 class="font-display text-3xl font-black">Quản trị cửa hàng</h1><div id="adBox" class="mt-6"></div></section>''')
pages['gio-hang.html']=('Giỏ hàng','cart','''
<section class="mx-auto mt-8 max-w-7xl px-4"><h1 class="font-display text-3xl font-black">Giỏ hàng</h1><div id="cartBox" class="mt-6"></div></section>''')
pages['thanh-toan.html']=('Thanh toán','checkout','''
<section class="mx-auto mt-8 max-w-6xl px-4"><h1 class="font-display text-3xl font-black">Thanh toán</h1><div id="coBox" class="mt-6"></div></section>''')
pages['don-hang.html']=('Đơn hàng của tôi','orders','''
<section class="mx-auto mt-8 max-w-4xl px-4"><h1 class="font-display text-3xl font-black">Đơn hàng của tôi</h1><div class="mt-6 flex flex-wrap gap-2" id="oTabs"></div><div id="oList" class="mt-6 space-y-4"></div></section>''')

pages['dang-nhap.html']=('Đăng nhập / Đăng ký','auth',f'''
<section class="mx-auto grid max-w-5xl items-center gap-10 px-4 py-14 md:grid-cols-2">
<div class="stage small hidden md:block"><div class="ring3d"></div><img src="assets/s1.svg" alt="" class="hero-shoe"></div>
<div class="rounded-3xl bg-white p-8 shadow-sm ring-1 ring-gray-200"><div class="flex gap-2 rounded-full bg-gray-100 p-1" role="tablist"><button id="tabIn" class="tab on" role="tab">Đăng nhập</button><button id="tabUp" class="tab" role="tab">Đăng ký</button></div>
<form id="fIn" class="mt-6 space-y-4" novalidate><div><label class="lbl" for="e1">Email</label><input id="e1" type="email" required {inp}></div>
<div><label class="lbl" for="p1">Mật khẩu</label><input id="p1" type="password" required {inp}></div><p id="eIn" class="hidden text-sm font-semibold text-sale" role="alert"></p>
<button class="w-full rounded-full bg-brand py-3.5 font-bold text-white hover:bg-ink">Đăng nhập</button></form>
<form id="fUp" class="mt-6 hidden space-y-4" novalidate><div><label class="lbl" for="n2">Họ và tên</label><input id="n2" required {inp}></div>
<div><label class="lbl" for="e2">Email</label><input id="e2" type="email" required {inp}></div>
<div><label class="lbl" for="p2">Mật khẩu (tối thiểu 6 ký tự)</label><input id="p2" type="password" required {inp}></div>
<div><label class="lbl" for="p3">Nhập lại mật khẩu</label><input id="p3" type="password" required {inp}></div><p id="eUp" class="hidden text-sm font-semibold text-sale" role="alert"></p>
<button class="w-full rounded-full bg-brand py-3.5 font-bold text-white hover:bg-ink">Tạo tài khoản</button></form></div></section>''')

pages['lien-he.html']=('Liên hệ','contact',f'''
<section class="bg-gray-100 py-10"><div class="mx-auto max-w-7xl px-4"><h1 class="font-display text-3xl font-black">Liên hệ STRIDE</h1><p class="mt-1 text-gray-600">Cần tư vấn size hoặc theo dõi đơn hàng? Nhắn cho chúng tôi.</p></div></section>
<section class="mx-auto mt-10 grid max-w-6xl gap-8 px-4 md:grid-cols-2">
<div class="space-y-4"><div class="rounded-2xl bg-white p-6 ring-1 ring-gray-200"><h3 class="font-display text-base">Cửa hàng</h3><p class="mt-1 text-gray-600">123 Nguyễn Huệ, Quận 1, TP.HCM</p></div>
<div class="rounded-2xl bg-white p-6 ring-1 ring-gray-200"><h3 class="font-display text-base">Hotline</h3><p class="mt-1 text-gray-600">1900 6868 – hello@stride.vn</p></div>
<div class="rounded-2xl bg-white p-6 ring-1 ring-gray-200"><h3 class="font-display text-base">Giờ mở cửa</h3><p class="mt-1 text-gray-600">8:00 – 21:30 mỗi ngày, kể cả lễ.</p></div>
<div class="rounded-2xl bg-white p-6 ring-1 ring-gray-200"><h3 class="font-display text-base">Câu hỏi thường gặp</h3><details class="mt-2 border-t border-gray-100 py-2"><summary class="cursor-pointer font-semibold">Đổi trả như thế nào?</summary><p class="mt-1 text-sm text-gray-600">Đổi size hoặc trả hàng trong 30 ngày nếu giày chưa qua sử dụng.</p></details><details class="border-t border-gray-100 py-2"><summary class="cursor-pointer font-semibold">Bao lâu nhận hàng?</summary><p class="mt-1 text-sm text-gray-600">2 giờ nội thành, 2–4 ngày các tỉnh khác.</p></details><details class="border-t border-gray-100 py-2"><summary class="cursor-pointer font-semibold">Chọn size thế nào?</summary><p class="mt-1 text-sm text-gray-600">Xem bảng size trong trang chi tiết sản phẩm, nếu phân vân hãy chọn lớn hơn nửa size.</p></details></div></div>
<form id="contactForm" class="space-y-4 rounded-3xl bg-white p-8 shadow-sm ring-1 ring-gray-200">
<div><label class="lbl" for="c1">Họ và tên</label><input id="c1" required {inp}></div><div><label class="lbl" for="c2">Email</label><input id="c2" type="email" required {inp}></div>
<div><label class="lbl" for="c3">Nội dung</label><textarea id="c3" rows="4" required {inp}></textarea></div><button class="w-full rounded-full bg-brand py-3.5 font-bold text-white hover:bg-ink">Gửi tin nhắn</button></form></section>''')

for f,(t,k,b) in pages.items():
    open(os.path.join(R,f),'w').write(page(t,k,b))
print('built')
