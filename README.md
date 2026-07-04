# ELIZA Chatbot (Python)

# นางสาว ภูริชชยาพัชร์ สุพรรณ์ 6730301066

## รายละเอียด

โปรเจกต์นี้เป็น Chatbot แบบง่ายที่จำลองการทำงานของ ELIZA โดยใช้ภาษา Python และ Regular Expressions (Regex) เพื่อตรวจจับข้อความของผู้ใช้และตอบกลับตามเงื่อนไขที่กำหนด

## คุณสมบัติ

- ตรวจจับข้อความที่มีคำว่า `I am stressed`

- ตรวจจับคำว่า `always`

- ตรวจจับคำว่า `all`

- ตรวจจับข้อความที่มีคำว่า `I want`

- พิมพ์ `bye` เพื่อออกจากโปรแกรม

- หากไม่ตรงกับเงื่อนไขใด โปรแกรมจะตอบว่า `PLEASE TELL ME MORE.`

## สิ่งที่ต้องมี

- Python 3.x
> โปรแกรมใช้เฉพาะไลบรารี `re` ซึ่งเป็นไลบรารีมาตรฐานของ Python ไม่ต้องติดตั้งเพิ่มเติม

## วิธีรันโปรแกรม

1. ดาวน์โหลดไฟล์ `ELIZA.py`

2. เปิด Visual Studio Code หรือ Terminal

3. ไปยังโฟลเดอร์ที่เก็บไฟล์

4. รันโปรแกรมด้วยคำสั่ง

```bash

python ELIZA.py

```

หรือ

```bash

python3 ELIZA.py

```

## ตัวอย่างการทำงาน

```text

ELIZA: Hello! How can I help you today?

You: I am stressed because of my exams.

ELIZA: WHY DO YOU THINK YOU ARE STRESSED?

You: My teacher always gives too much homework.

ELIZA: CAN YOU THINK OF A SPECIFIC EXAMPLE?

You: All my classmates are smarter than me.

ELIZA: IN WHAT WAY?

You: I want to do better.

ELIZA: PLEASE TELL ME MORE.

You: Bye

ELIZA: GOODBYE!

```

## หลักการทำงาน

1. โปรแกรมแสดงข้อความต้อนรับผู้ใช้

2. รับข้อความจากผู้ใช้ผ่าน `input()`

3. ใช้ `re.search()` ตรวจสอบรูปแบบข้อความ

4. หากตรงกับเงื่อนไข จะตอบกลับตามที่กำหนด

5. หากผู้ใช้พิมพ์ `bye` โปรแกรมจะแสดง `GOODBYE!` และสิ้นสุดการทำงาน

6. หากข้อความไม่ตรงกับเงื่อนไขใด จะตอบว่า `PLEASE TELL ME MORE.`
 