# 📘 Learning Log — 20_Job_Log_Report.py
<br> Scheduler เขียน log ของแต่ละ job เป็น dictionary: ชื่อ job, สถานะ (SUCCESS/FAILED), จำนวนแถวที่โหลด (rows), เวลาที่ใช้ (seconds)
ทีมต้องการรายงาน: ความเร็วในการโหลด, job ที่โหลดเยอะสุด, job ที่ล้มเหลว, และจำนวน alert

> อัปเดตทุกครั้งที่เรียนจบ 1 Topic หรือทำ 1 Issue เสร็จ

---

## สรุปภาพรวม (Progress Tracker)

| Issue # | หัวข้อ | สถานะ | วันที่เริ่ม | วันที่ Merge |
|---|---|---|---|---|
| #44 | Job Log Report (Variable Scope และ lambda) | 🟢 Merged | 2026.11.30 18:39 | 2026.12.18 18:51 |

สถานะ: 🔴 Not Started · 🟡 In Progress · 🟢 Merged · 🔵 Blocked

---

## 📅 [2026.11.30] — Issue #44: [20_Job_Log_Report.py]

### สิ่งที่เรียน / ทำวันนี้
#### Part A : Copy 2 function From #18
- `printTitle`, `printInfo`
#### Part B : Check rows is Big Load ? and return is bool
#### Part C : Calculate Speed if seconds <= 0 return 0
#### Part D : Alert Counter (global keyword เทียบกับ return)
#### Part H : Main loop and Control check
#### Part E : Top Jobs (sorted + lambda)
#### Part F : Failed Jobs และ Big Success Jobs (filter + lambda)
#### Part H-1 : [SCOPE] (ค่า global speed, alert_count, failed_count)
#### Part H-2 : Control check
#### Part H-3 : Print SUMMARY

### 🧰 What I used
- variable scope (local, global)
- lambda with `sorted`, `filter`, and `map`.

### Concept ใหม่ที่เจอ
| Concept | สรุปสั้นๆ ในแบบตัวเอง | ลิงก์อ้างอิง (ถ้ามี) |
|---|---|---|
| ตั้งชื่อ loop variable ตามสิ่งที่วน | (`failed_job` วน `failed_jobs`) และอ่านค่าจาก loop variable ตรง ๆ |---|
| lambda | ใช้ชื่อ parameter ของ lambda แบบเดียวกันทุกที่ (`job`) ซึ่งเป็น local ของ lambda เอง |---|

### ปัญหาที่เจอ + วิธีแก้
- **ปัญหา:**  ตอนพิมพ์รายชื่อ ใช้ตัวแปร job ที่เหลือจาก loop ก่อนหน้า แทนที่จะใช้ item ไม่มี error เตือนเลย และผลลัพธ์ก็ดูสมเหตุสมผล (ได้ชื่อ job จริง) แต่ผิด
- **สาเหตุ:**  มีการแก้ไข ชื่อ variable ของ loop แต่ไม่แก้ไขภายใน loop
- **วิธีแก้:**   เปลี่ยน job เป็น item ให้ตรงกับตัวแปรที่ loop นั้นวนอยู่

### Feedback จาก Code Review
- Comment ที่ได้รับ: <br> lambda ใช้ตัวแปร `rows` จากข้างนอก ไม่ใช้ item ของ lambda เอง <br> failed_count` เป็นเลข `2` ที่พิมพ์ตายตัว และไม่ได้เรียก `addAlert()` / `nextCount()`
- สิ่งที่ต้องแก้/ปรับปรุง: <br> ใช้ค่าจาก item ที่ lambda รับมา (`y['rows']`) <br> สร้าง `failed_count = 0` ก่อน loop และนับจริงใน loop
- Insight ที่ได้จาก feedback นี้: <br> ตัวแปรใน loop ไม่หายเมื่อ loop จบ โค้ดส่วนอื่นอ่านไปใช้ได้แบบไม่มี error <br> ตัวเลขที่พิมพ์ตายตัวทำให้ตัวตรวจ FAIL ไม่ได้ ต้องนับจริงเสมอ

### สิ่งที่จะทำต่อ (Next Steps)
- ทบทวนเรียนรู้ `file i/o` และจะกลับมา Pracice coding again
---

## 🧠 คลัง Concept สะสม (Cheat Sheet ส่วนตัว)

> ย้าย concept สำคัญจากด้านบนมารวมไว้ที่นี่ และเอา คลัง Concept สะสม ของไฟล์ก่อนหน้ามารวม เพื่อไว้อ่านทบทวน

### Python
- พอสามารถที่จะคำสั่ง print() ในรูปแบบ f-string การจัดแนวได้ `:^50`, `:<50`การตั้งชื่อตัวแปรที่สื่อความหมาย
- การสร้าง Variable เก็บข้อความไว้ก่อน แล้วค่อยนำมาใช้ใน print()จะทำให้ แก้ไข Code จุดเดียว
- Casting ทันทีตอนรับ input
- Decimal ตัวเลขอย่าง เงิน, BMI, หรือคะแนน ควรจะ Used :`.2f`
- Variable อักษรตัวใหญ่ทั้งหมดจะเป็น constants ค่าคงที่
- alignment การจัดคอลัมน์ให้ตรงกัน โดยใช้ `:<15`
- `in` เป็นตัวดำเนินการ (operator) return is True / False ใช้ในการตรวจสอบ สมาชิกภายในนั้น
- Off-by-one error (OBOE) เวลาเขียนเงื่อนไขช่วงตัวเลข (range) ต้องคิดถึงขอบเขตของความต้องการจริงๆๆ
- chaining comparison คือ การรวมเงื่อนไข ทำให้ code สั้นและอ่านง่าย
- Casting value ที่เป็น จำนวนเงิน สมควรที่จะเป็น Data type `float`
- Nested if ทำความเข้าใจ Requirement ว่าอันไหนเป็น ปัจจัยหลัก ต้องเป็น If นอก หรือ If หลัก
- Comment ใน Nested if เป็นเรื่องสำคัญมาก เพราะเป็นความซับซ้อนของ "เหตุผลเชิงธุรกิจ" (business logic) จะต้องทำให้สามารถมาอ่านย้อนหลังได้
- Comment ควรอยู่ "เหนือโค้ดที่ซับซ้อน" ไม่ใช่ "ท้ายทุกบรรทัด"
- หลัง `or` ไม่ควรใส่ String เฉย เพราะค่าจะเป็น True เสมอ
- `while` loop ควรจะสร้าง Safety Counter เพื่อป้องกัน infinite loop
- ตั้งตัวแปรสะสม ก่อน เข้า loop และอัปเดตด้วย +=
- `.strip()` ก็การลบ spacebar หน้าและหลังข้อมูลออก
- `.split()` คือการแยก ข้อมูลออกโดยยึด ช่องว่าง หรือ ข้อมูลที่ระบุภายใน วงเล็บ Retrun เป็น List
- ระวังการใช้ `.find('@')`คืน -1
- `.title()` เป็นการทำให้ ตัวอักษรแรกของคำตัวใหญ่
- `.remove()` ลบ ตัวแรก ใน list
- `sort()` ค่าที่ sort จะเปลี่ยนไปทันที แต่ถ้าต้องการ เก็บค่าเดิม ให้ใช้ `variable_new = sorted(unique_ids)`
- `tuple` unchangeable และ  อย่าแก้ tuple เดิม ให้สร้างอันใหม่
- `unpack tuple` จำนวนช่องจะต้อง ตรงกับ variable เท่านั้น ดังนั้น ก่อน `unpack` ควจเช็ค len(tuple) ก่อนเสมอ เพื่อป้องกัน `ValueError`
- `set` ไม่มีลำดับ จะเปลี่ยน data type เป็น list เพื่อ sort เพื่อเรียงลำดับในการแสดงผล
- `dics` สามาารถ Group by คือรูปแบบรวมยอดต่อกลุ่ม `d[key] = d.get(key, 0) + ค่า`
- `dics` สามารถ ใช้ loop ดึงจากข้อมูลใน Dictionary แทนการเขียนชื่อหมวดไว้ตายตัว
- 0 หารไม่ได้ตามหลักการ จะต้องทำการเช็คก่อน และ ตรวจ "ตัวหาร" ไม่ใช่ "ผลลัพธ์" คือ ค่าว่าง ไม่ใช่ 0
- Ternary if `ตัวแปร = [ค่าที่จะได้ถ้าจริง] if [เงื่อนไข] else [ค่าที่จะได้ถ้าเท็จ]`
- List Comprehension `[ expression for item in iterable if condition ]`
- `default parameter` สามารถส่งจาก Argument ไปเปลี่ยนได้ด้วย
- list of tuple หากต้อง วน loop ควร tuple unpacking ต่อ for เลย
- `*args` หากสร้าง Function รับ parameter เป็น `*args` และ Argument ที่ส่งไปเป็น List ให้ใส่ *หน้า list
- ลำดับ parameter ที่ถูกต้อง = parameter ปกติ  →  default value  →  *args  →  **kwargs
- return หลายค่า เขียน return a, b, c จริง ๆ แล้วคือส่ง tuple 1 ก้อน แล้วรับด้วย tuple unpacking: x, y, z

### Git / GitHub Workflow
- Git workflow : branch → Coding → ทดสอบรันก่อน commit → Commit → Push → PR → review → merge
- เขียน commit message ให้คนอื่นเข้าใจได้
- Milestone ช่วยบอกว่า sprint นี้ทำอะไร และมีระยะที่กำหนด จะคล้ายที่เรียน Software engineering -> Software process
- commit เช็ค "Current branch" ทุกครั้งก่อน commit
- One Issue, one PR. อย่าแอบแก้เรื่องอื่นใน PR เดียวกัน

### Data Engineering
- CSV เป็นรูปแบบไฟล์ที่ใช้ส่งข้อมูลระหว่างระบบมากที่สุด
- CSV ต้องระวังเรื่อง comma หลุดเข้าไปในข้อมูล จะทำให้ไฟล์ CSV อ่านผิดคอลัมน์ทันที
- Data Number เก็บข้อมูลต้นฉบับเท่านั้น
- customer_id ควรเก็บเป็น String
- Data ก่อนข้อมูลจะถูกส่งเข้าระบบ ต้องผ่านการตรวจสอบคุณภาพก่อนเสมอ เพื่อไม่ให้ bad data
- "จัดกลุ่ม/จัดระดับข้อมูล" (data classification) ตามเงื่อนไขหลายชั้น ถูกใช้ต่อใน dashboard หรือ การ Analysis
- การแยก นามสกุลไฟล์ จะสามารถช่วยในการนำไปดำเนินการต่อได้งานขึ้น
- Summary ควรมีเงื่อนไขในการเช็ค ทั้งหมดว่าทำสำเร็จครบทุกส่วน เพื่อป้องกันการเข้าใจผิด เพราะการนำข้อมูลที่ไม่ครบหรือไม่สมบูรณ์ ไปใช้ต่อไม่สมควร
- Failed rows ต้องไม่ปนใน Total ข้อมูลที่ไม่ผ่านการตรวจห้ามถูกนำไปคำนวณต่อ ไม่งั้นรายงานจะผิดทั้งฉบับ
- ข้อมูลช่องว่างแอบมา ต้องจัดการก่อนเลยโดยใช้ `.strip()` เป็นเครื่องมือพื้นฐานของงาน data
- ทำความสะอาด + ตรวจรูปแบบ เป็นการ clean ก่อนทำให้กฎ validation เรียบง่าย
- เก็บค่าต้นฉบับไว้เสมอ เพื่อ debug เทียบความเปลี่ยนแปลง
- เก็บ ID ที่ผิดไว้ใน list แล้วรายงานออกมา จะทำให้รู้ว่าอะไรถูกตัดทิ้ง
- หลังจาก validation จำเป็นต้อง Always say why. แถวที่ถูกปฏิเสธต้องมีเหตุผลบอก ทีม Data ต้องไปแก้ที่ต้นทางได้
- Reconciliation ช่วยให้ตรวจสอบความถูกต้องของข้อมูลเพื่อ และให้เป็นฐานข้อมูลเดียว รักษาความเป็นมาตราฐานข้อมูล
- Group By (รวมยอดต่อกลุ่ม) : รวมหลายแถวให้เหลือ 1 แถวต่อ 1 กลุ่ม เช่น ยอดขายรวมต่อหมวด
- Lookup Table : ตารางเล็ก ๆ ที่ใช้ แปลงรหัสเป็นชื่อ
- Data-driven Code vs Hard-coding ข้อมูลเปลี่ยนรูปไปจากที่คาดไว้: ข้อมูลจริงเปลี่ยนเสมอ โค้ดที่วนจากข้อมูลจึงทนกว่า
- พอเข้าใจ พื้นฐาน คิดเป็น stage : Extract → Clean → Validate → Transform → Load/Report และเราต้องเป็นเป็น Part ในการใช้งาน หรือทำงาน ง่ายต่อการ Test หรือ ตรวจสอบ
- Control checks ทำให้รายงาน และข้อมูลที่ผ่าน stage น่าเชื่อถือได้
- 1 function ทำ 1 งาน เพราะทดสอบและแก้ไขง่ายกว่า
- Data work => clean ก่อนเช็ก, edge case, control check
- การใช้ dict[key] กับข้อมูลที่ต้องมีเสมอ ช่วยให้ตรวจพบปัญหา Missing Required Fields ได้ทันที แทนที่จะปล่อยให้ค่า None ไหลไปยังขั้นตอนประมวลผลถัดไป
- การใช้ .get() เหมาะกับการเข้าถึงข้อมูลที่อาจไม่มี Key อยู่ใน Dictionary เพื่อรองรับข้อมูลที่ไม่สมบูรณ์ได้ ช่วยให้กระบวนการประมวลผลข้อมูลมีความยืดหยุ่นและลดปัญหาจาก Missing Data
---