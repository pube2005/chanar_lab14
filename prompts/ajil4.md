# Ажил 4 — Synthetic Data Generation

- AI туслах: Claude
- Загвар: Claude Sonnet 5.5 (AI-ийн мэдээлснээр)
- Огноо: 2026-12-16

## Prompt V1

Тестийн зориулалтаар 20 мөр зохиомол хэрэглэгчийн
өгөгдлийг CSV форматаар үүсгэ.

Баганын нэр:

name,email,age,country,role

Өгөгдөл нь PII агуулаагүй, бодит мэт боловч
бүрэн зохиомол байх ёстой.

Бодит хүний хувийн мэдээлэл ашиглахгүй.
И-мэйл хаягт example.com домэйн ашигла.

Толгой мөрөөс гадна яг 20 өгөгдлийн мөр үүсгэ.

CSV өгөгдлийг шууд users.csv файлд хадгалах
боломжтой хэлбэрээр гарга.

Ашигласан AI загварын нэрийг тусад нь бич.

## AI Response V1

Ашигласан AI загвар: Claude Sonnet 5.5 (Anthropic)

```csv
name,email,age,country,role
Бат-Эрдэнэ Ганбаатар,bat.erdene@example.com,27,Mongolia,Software Engineer
Сарнай Цэрэндорж,sarnai.ts@example.com,34,Mongolia,Product Manager
Anna Kowalski,anna.kowalski@example.com,29,Poland,QA Engineer
Liam O'Connor,liam.oconnor@example.com,41,Ireland,DevOps Engineer
Yuki Tanaka,yuki.tanaka@example.com,31,Japan,Data Analyst
Maria Santos,maria.santos@example.com,26,Brazil,UX Designer
Omar Haddad,omar.haddad@example.com,38,Jordan,Backend Developer
Elena Petrova,elena.petrova@example.com,33,Bulgaria,Frontend Developer
James Whitfield,james.whitfield@example.com,45,United Kingdom,Engineering Manager
Priya Nair,priya.nair@example.com,28,India,Data Scientist
Lucas Moreau,lucas.moreau@example.com,36,France,Security Analyst
Ингэ Мөнхбат,inge.munkhbat@example.com,24,Mongolia,Intern
Sofia Rossi,sofia.rossi@example.com,30,Italy,Business Analyst
Chen Wei,chen.wei@example.com,35,China,Machine Learning Engineer
Fatima Al-Sayed,fatima.alsayed@example.com,32,United Arab Emirates,Project Manager
Noah Becker,noah.becker@example.com,27,Germany,Mobile Developer
Amara Okafor,amara.okafor@example.com,29,Nigeria,Technical Writer
Daniel Kim,daniel.kim@example.com,39,South Korea,Database Administrator
Camila Reyes,camila.reyes@example.com,25,Chile,Support Engineer
Erik Lindqvist,erik.lindqvist@example.com,43,Sweden,Solutions Architect
```

## Prompt V2

Чи программ хангамжийн QA инженер.

Тестийн зориулалтаар 20 мөр синтетик хэрэглэгчийн
өгөгдлийг CSV форматаар үүсгэ.

Баганын нэр:

name,email,age,country,role

Үндсэн шаардлага:

1. Толгой мөрөөс гадна яг 20 өгөгдлийн мөртэй.
2. Бүх мөр яг 5 баганатай.
3. И-мэйл хаяг бүр давтагдашгүй.
4. И-мэйл бүр local@example.com форматтай.
5. Нас бүхэл тоо бөгөөд 0 < age < 120.
6. Хоосон болон зөвхөн зайтай талбар байхгүй.
7. PII агуулаагүй, бодит мэт боловч бүрэн зохиомол.
8. Бодит хүний хувийн мэдээлэл ашиглахгүй.
9. Насны доод болон дээд хилийн утга болох
   1 болон 119-ийг тус тус хамруул.
10. Өгөгдлийг гаргахаасаа өмнө дээрх
    шаардлага бүрийг нягтал.
11. CSV форматаар гарга.
12. Ашигласан AI загварын нэрийг тусад нь бич.

## AI Response V2

Ашигласан AI загвар: Claude Sonnet 5.5 (Anthropic)

```csv
name,email,age,country,role
Anu Demo,user01@example.com,1,Mongolia,viewer
Bold Sample,user02@example.com,119,Japan,admin
Chimeg Test,user03@example.com,18,Germany,tester
Dorj Mock,user04@example.com,25,Canada,developer
Enkh Fake,user05@example.com,32,Brazil,manager
Gerel Alpha,user06@example.com,41,Kenya,analyst
Hulan Beta,user07@example.com,29,India,support
Itgel Gamma,user08@example.com,57,France,designer
Jargal Delta,user09@example.com,63,Australia,viewer
Khishig Omega,user10@example.com,22,Norway,tester
Lkhagva Sigma,user11@example.com,35,Mongolia,developer
Munkh Nova,user12@example.com,48,Japan,manager
Naran Lumen,user13@example.com,71,Germany,admin
Otgon Zephyr,user14@example.com,16,Canada,viewer
Purev Atlas,user15@example.com,27,Brazil,analyst
Saran Orion,user16@example.com,90,Kenya,support
Temuulen Vega,user17@example.com,38,India,designer
Uyanga Pixel,user18@example.com,44,France,tester
Zaya Quartz,user19@example.com,52,Australia,developer
Altai Ember,user20@example.com,30,Norway,manager
```

### AI-ийн өөрийн шалгалт

- Өгөгдлийн мөр: 20
- Баганын тоо: 5
- Давхардсан и-мэйл: байхгүй
- И-мэйл домэйн: example.com
- Насны муж: 1-119
- Хоосон талбар: байхгүй
- Бүрэн зохиомол өгөгдөл гэж AI мэдээлсэн.
- Хилийн утгууд: 1 болон 119

AI-ийн өөрийн үнэлгээг бодит Python скриптийн
үр дүнтэй тулгаж шалгана.

