# ELIZA
# ELIZA Chatbot (Python)
## รายละเอียด
โปรเจกต์นี้เป็น Chatbot แบบง่ายที่จำลองการทำงานของ ELIZA โดยใช้ภาษา Python และ Regular Expressions (Regex) เพื่อตรวจจับข้อความของผู้ใช้และตอบกลับตามกฎที่กำหนด
## ความสามารถ
- ตอบคำถามเมื่อผู้ใช้บอกว่ากำลังเครียด
- ตรวจจับคำว่า "always"
- ตรวจจับคำว่า "all"
- ตรวจจับประโยคที่ขึ้นต้นด้วย "I want"
- พิมพ์ "bye" เพื่อออกจากโปรแกรม
## สิ่งที่ต้องมี
- Python 3.x
> ไม่ต้องติดตั้งไลบรารีเพิ่มเติม เพราะใช้ `re` ซึ่งเป็นไลบรารีมาตรฐานของ Python
## วิธีรันโปรแกรม
1. บันทึกไฟล์เป็น `eliza.py`
2. เปิด Terminal หรือ Command Prompt
3. ไปยังโฟลเดอร์ที่เก็บไฟล์
  ```bash
  cd path/to/project
  ```
4. รันโปรแกรม
  ```bash
  python eliza.py
  ```
  หรือ
  ```bash
  python3 eliza.py
  ```
## ตัวอย่างการใช้งาน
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
1. รับข้อความจากผู้ใช้
2. ใช้ Regular Expressions (`re.search()`) เพื่อตรวจสอบรูปแบบข้อความ
3. หากข้อความตรงกับเงื่อนไข โปรแกรมจะตอบกลับตามที่กำหนด
4. หากไม่ตรงกับเงื่อนไข โปรแกรมจะตอบว่า `PLEASE TELL ME MORE.`
5. เมื่อผู้ใช้พิมพ์ `bye` โปรแกรมจะจบการทำงาน