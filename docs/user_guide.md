# คู่มือผู้ใช้

## โมดูลนี้ใช้ทำอะไร

โมดูลนี้ช่วยให้ Invoice ดึงข้อมูลโครงการลูกค้า
มาจาก Sale Order อัตโนมัติ

## ผู้ใช้จะเห็นอะไร

- เมื่อสร้าง Invoice จาก Sale Order
- ระบบจะเติมค่า `customer_project_from_sale` ให้เอง
- ถ้า Invoice เชื่อมกับบรรทัดขายอยู่ ระบบยังหาค่าได้ แม้ `invoice_origin` ว่าง

## วิธีใช้งานแบบง่าย

1. ไปที่เมนู `Sales`
2. สร้างหรือเปิด `Sale Order`
3. เลือกค่า `Customer Project`
4. ยืนยัน Sale Order
5. สร้าง Invoice
6. เปิด Invoice ที่สร้างขึ้น
7. ตรวจว่าฟิลด์ `customer_project_from_sale` มีค่าตรงกับเอกสารขาย

## ตัวอย่างการใช้งาน

- Sale Order ระบุ `Customer Project = Project A`
- เมื่อสร้าง Invoice จากใบขายนี้
- Invoice ควรแสดง `customer_project_from_sale = Project A`

## เรื่องที่ควรรู้

- โมดูลนี้ไม่ได้สร้างโครงการใหม่
- โมดูลนี้ช่วยดึงข้อมูลที่มีอยู่แล้วจากเอกสารขาย
- ถ้า Sale Order ไม่มี `Customer Project` ระบบก็จะไม่มีค่าให้ดึงมา

## ถ้าเจอปัญหา

ดูไฟล์ `docs/troubleshooting.md`
