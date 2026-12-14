# FastAPI — o'z so'zlarim bilan

> Bu faylda faqat o'zim aytgan gaplar bor. Ustoz faqat imloni tuzatgan.

## 1. `FastAPI()` va `app`

`FastAPI()` o'zi bitta klass ekan. `app` esa o'zgaruvchi, ya'ni o'sha qolipdan qurilgani, lekin ichida hali hech narsa yo'q.

## 2. Endpoint

Endpoint ikkita qismdan iborat ekan: birinchisiga metod, ikkinchisiga esa joylashuv yoziladi ekan, ya'ni manzil.

Uning pastidan funksiya yaratiladi ekan.

## 3. `{}`

`{}` lug'at hisoblanadi, ichida esa kalit bilan qiymat bo'ladi.

## 4. Status kodlar

- `/docs` ga kirganda 200 chiqdi, chunki biz o'qiyapmiz.
- Metod POST bo'lsa, bu yaratish degani, ya'ni 201 POST bilan bog'liq.
- So'rov aybdor, "topilmadi" degani 404.

## 5. `in`

`in` — "ichida" degan ma'noda. `if task_id in tasks` — bu yerda `task_id` degan narsa `tasks` ichida yo'q-ku.

## 6. List, indeks va `-1`

- Agar bironta foydalanuvchini o'chirsak, uning raqami pastga tushib qoladi-ku.
- `append` bo'lgani uchun unga bildirib qo'yish, ya'ni u indeks bilan hisobga olgani uchun `-1` qilib qo'shyapmiz.

## 7. Qiymat qayerdan olinadi

Manzildan olinadi, agar manzilda `{}` bo'lsa. Tanadan (JSON) olinadi, agar turi qolip bo'lsa.

## 8. List qayerda yashaydi

Server qayta ishga tushsa, list yo'qoladi, chunki xotirada saqlangan.
