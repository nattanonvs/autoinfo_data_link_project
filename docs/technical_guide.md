# คู่มือช่าง

## ขอบเขต

- Odoo 15
- โมดูลนี้เป็นการต่อยอด `account.move`
- จุดหลักของ logic อยู่ที่ `models/account_move.py`

## โมดูลนี้ทำงานอย่างไร

โมดูล override เมธอดคำนวณ `_compute_value_from_sale_order`
เพื่อหา `customer_project_from_sale` จากข้อมูลขาย

ลำดับการหาโดยสรุป:

1. พยายามอ่านจาก `invoice_line_ids.sale_line_ids.order_id.customer_project`
2. ถ้าเจอค่า จะใช้ค่านั้นทันที
3. ถ้ายังไม่เจอ จะตั้งค่าเป็นว่างก่อน
4. ถ้าเป็น `out_invoice` และยังมี `invoice_origin`
   ระบบจะค้น `sale.order` ตามชื่อเอกสารและบริษัท
5. ถ้าเจอ Sale Order จะนำ `customer_project` มาใส่ให้ Invoice

## Dependencies

- `autoinfo_data_link_base`
- `account`
- `sale`
- `project`
- `dtr_sales`
- `dtr_customer_invoices`

## ไฟล์สำคัญ

- `__manifest__.py`
- `models/account_move.py`
- `tests/test_invoice_customer_project_from_sale.py`

## การทดสอบขั้นต่ำ

เทสต์ของโมดูลตรวจกรณีสำคัญนี้:

- Invoice ถูกสร้างจาก Sale Order
- มีความเชื่อมโยงผ่าน `sale_line_ids`
- แม้ `invoice_origin` ถูกล้างออก
- ค่า `customer_project_from_sale` ยังต้องหาได้ถูกต้อง

## หมายเหตุสำหรับช่าง

- ถ้าฟิลด์ `customer_project` ไม่มีใน `sale.order` โมดูลนี้จะทำงานไม่ครบตามที่ออกแบบ
- ถ้าความเชื่อมโยงระหว่าง invoice line กับ sale line หาย ระบบจะ fallback ไปใช้ `invoice_origin` เฉพาะกรณีที่ยังมีค่า
