# autoinfo_data_link_project (Odoo 15)

## โมดูลนี้คืออะไร

โมดูลนี้ช่วยดึงข้อมูล `Customer Project` จากเอกสารขาย
มาแสดงต่อบนใบแจ้งหนี้ (Invoice) ให้ใช้งานต่อได้ง่ายขึ้น

## โมดูลนี้ทำอะไรได้

- อ่าน `customer_project` จาก `sale.order`
- ส่งค่ามาที่ฟิลด์ `customer_project_from_sale` บน `account.move`
- ทำงานได้ทั้งกรณีที่ Invoice ยังมี `invoice_origin`
- และกรณีที่ `invoice_origin` ว่าง แต่ยังมีความเชื่อมโยงผ่าน `sale_line_ids`

## เหมาะกับกรณีไหน

- ต้องการให้ Invoice รู้ว่าอ้างอิงมาจากโครงการลูกค้าไหน
- ต้องการลดการกรอกข้อมูลซ้ำ
- ต้องการให้ข้อมูลโครงการยังตามมาถูก แม้ต้นทางบางฟิลด์จะว่าง

## สิ่งที่ต้องมี

- Odoo 15
- โมดูล `autoinfo_data_link_base`
- โมดูล `account`
- โมดูล `sale`
- โมดูล `project`
- โมดูล `dtr_sales`
- โมดูล `dtr_customer_invoices`

## ติดตั้งแบบสั้น

1. วางโมดูลไว้ใน addons path
2. อัปเดตรายการ Apps
3. ติดตั้งโมดูล `autoinfo_data_link_project`

## การใช้งานแบบสั้น

1. สร้าง Sale Order
2. เลือก `Customer Project` ที่เอกสารขาย
3. ยืนยันรายการขาย
4. สร้าง Invoice จาก Sale Order
5. เปิด Invoice แล้วตรวจค่าที่ฟิลด์ `customer_project_from_sale`

## เอกสารเพิ่มเติม

- `docs/user_guide.md`
- `docs/technical_guide.md`
- `docs/troubleshooting.md`

## Change Log (สรุป)

- 2026-07-03
  - เพิ่ม dependency `dtr_customer_invoices` ใน `__manifest__.py`
  - เพิ่ม README และเอกสารภาษาไทยแบบง่าย
  - ปรับเวอร์ชันเป็น `15.0.1.0.2`

## Ownership

- ผู้ดูแลโมดูล: The Auto-Info Co., Ltd.

## Credits

Development Team: The Auto-Info Co., Ltd. : Dev Team / Mr. Nattanon Vinyangkoon – Project conception, implementation, and thorough review of all deliverables.

AI Coding Assistant: TRAE SOLO / MICROSOFT 365 COPILOT - Utilized to support code generation and productivity improvements under human oversight.

## License

LGPL-3
