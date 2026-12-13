const SIZES=[38,39,40,41,42,43,44];
const PRODUCTS=[
{id:1,name:'Stride Aero 01',cat:'Chạy bộ',price:2490000,old:null,img:'s1',rating:4.8,sold:1320,stock:48,tag:'Mới',added:12,desc:'Upper lưới thoáng khí, đế đệm êm phản hồi tốt, phù hợp chạy 5–10 km mỗi ngày.'},
{id:2,name:'Stride Pulse Blue',cat:'Lifestyle',price:2190000,old:2790000,img:'s2',rating:4.7,sold:2410,stock:30,tag:'',added:9,flash:100,desc:'Màu xanh nổi bật, form gọn, dễ phối đồ đi học, đi làm và đi chơi.'},
{id:3,name:'Stride Night Grey',cat:'Chạy bộ',price:2890000,old:null,img:'s3',rating:4.9,sold:3105,stock:21,tag:'Hot',added:7,desc:'Đế carbon nhẹ, ôm chân, bám đường tốt cả khi trời ẩm.'},
{id:4,name:'Stride Cloud Low',cat:'Lifestyle',price:1990000,old:null,img:'s4',rating:4.6,sold:890,stock:60,tag:'',added:5,desc:'Cổ thấp tối giản, da tổng hợp dễ lau chùi, đệm lót mềm.'},
{id:5,name:'Stride Volt Max',cat:'Bóng rổ',price:3290000,old:3690000,img:'s5',rating:4.8,sold:760,stock:18,tag:'',added:6,flash:60,desc:'Đệm khí phía gót, cổ cao hỗ trợ cổ chân khi bật nhảy và đổi hướng.'},
{id:6,name:'Stride Shadow Pro',cat:'Bóng rổ',price:3490000,old:null,img:'s6',rating:4.9,sold:540,stock:25,tag:'Mới',added:11,desc:'Dòng cao cấp cho cầu thủ phong trào, đế cao su bám sân gỗ và sân xi măng.'},
{id:7,name:'Stride Sprint White',cat:'Chạy bộ',price:2590000,old:null,img:'s7',rating:4.7,sold:2870,stock:40,tag:'Hot',added:8,desc:'Trắng tinh gọn, trọng lượng chỉ 240 g, phù hợp chạy tốc độ.'},
{id:8,name:'Stride Pure Grey',cat:'Lifestyle',price:1890000,old:null,img:'s8',rating:4.5,sold:640,stock:55,tag:'',added:4,desc:'Tông xám trung tính, đi được cả tuần mà không cần nghĩ phối gì.'},
{id:9,name:'Stride Terra Run',cat:'Chạy bộ',price:2290000,old:2690000,img:'s9',rating:4.6,sold:980,stock:35,tag:'',added:3,flash:80,desc:'Đế gai bám tốt cho đường đất nhẹ và công viên.'},
{id:10,name:'Stride Court Light',cat:'Bóng rổ',price:2790000,old:null,img:'s10',rating:4.4,sold:310,stock:27,tag:'',added:10,desc:'Siêu nhẹ cho hậu vệ, phản hồi nhanh khi chuyển hướng.'},
{id:11,name:'Stride Street Black',cat:'Lifestyle',price:2090000,old:2490000,img:'s11',rating:4.7,sold:1740,stock:44,tag:'',added:2,flash:120,desc:'Đen tuyền cổ điển, đế dày 4 cm, tôn dáng.'},
{id:12,name:'Stride Fast Blue',cat:'Chạy bộ',price:2690000,old:null,img:'s12',rating:4.8,sold:1190,stock:33,tag:'Mới',added:13,desc:'Foam siêu nảy, upper dệt liền một khối, ôm chân như tất.'}];
const VOUCHERS=[
{code:'STRIDE10',title:'Giảm 10%',note:'Tối đa 300.000₫ · Đơn từ 500.000₫',type:'pct',val:10,max:300000,min:500000},
{code:'GIAM50K',title:'Giảm 50.000₫',note:'Đơn từ 1.000.000₫',type:'fix',val:50000,min:1000000},
{code:'FREESHIP',title:'Miễn phí vận chuyển',note:'Không giới hạn giá trị đơn',type:'ship',val:0,min:0}];
const REVIEWS=[
{n:'Minh Anh',r:5,t:'Giày đi êm, đúng size, giao nhanh hơn dự kiến.'},
{n:'Quốc Bảo',r:5,t:'Form đẹp ngoài đời hơn ảnh. Đóng gói cẩn thận.'},
{n:'Thu Hà',r:4,t:'Chất lượng tốt, mình đi nửa tháng chưa thấy bung keo.'},
{n:'Gia Huy',r:4,t:'Hơi ôm chân lúc đầu, đi vài ngày thì thoải mái.'}];

PRODUCTS[0].oos=[38];PRODUCTS[2].oos=[43,44];PRODUCTS[4].oos=[38,39];PRODUCTS[7].oos=[44];
