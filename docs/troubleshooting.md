# คู่มือแก้ปัญหา

## 1) Invoice ไม่แสดง `customer_project_from_sale`

สาเหตุที่พบบ่อย:

- Sale Order ต้นทางไม่มีค่า `Customer Project`
- Invoice ไม่ได้สร้างจาก Sale Order
- ความเชื่อมโยง `sale_line_ids` ไม่ครบ
- `invoice_origin` ว่าง และไม่มีลิงก์จากบรรทัดขายให้ใช้ต่อ

วิธีตรวจ:

1. เปิด Sale Order ต้นทาง
2. ตรวจว่าฟิลด์ `Customer Project` มีค่าหรือไม่
3. เปิด Invoice แล้วตรวจว่ามีบรรทัดที่เชื่อมกับ `sale_line_ids` หรือไม่
4. ถ้าไม่มี ให้ตรวจขั้นตอนสร้าง Invoice หรือ custom module อื่นที่เกี่ยวข้อง

## 2) ค่าโครงการลูกค้าไม่ตรง

สาเหตุที่พบบ่อย:

- มีหลาย Sale Order เกี่ยวข้องกับ Invoice เดียว
- ระบบเลือกค่าตัวแรกที่หาเจอจากความเชื่อมโยงของบรรทัดขาย

วิธีตรวจ:

1. ตรวจรายการ `sale_line_ids` ใน invoice lines
2. ตรวจว่าแต่ละ line มาจาก Sale Order ใด
3. ถ้าธุรกิจต้องการกติกาอื่น อาจต้องปรับ logic เพิ่ม

## 3) ติดตั้งโมดูลไม่ได้

สาเหตุที่พบบ่อย:

- ยังไม่มี dependency บางตัว เช่น `dtr_sales` หรือ `dtr_customer_invoices`
- addons path ยังไม่รวมโฟลเดอร์โมดูลนี้

วิธีแก้:

1. ตรวจ dependencies ใน `__manifest__.py`
2. ตรวจ addons path ของ Odoo
3. อัปเดต Apps List แล้วลองใหม่

## 4) เทสต์ไม่ผ่าน

จุดที่ควรเช็ก:

- ฐานทดสอบต้องมีโมดูล dependency ครบ
- สภาพแวดล้อมทดสอบต้องสร้างข้อมูลขายและ Invoice ได้ตามปกติ
- ถ้ามี custom อื่น override logic เดียวกัน อาจทำให้ผลไม่ตรง
