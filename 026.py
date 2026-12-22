import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="เช่ากล้องดิจิทัล",
    page_icon="📷"
)

#กำหนดราคาค่าเช่ากล้อง
prices = {
    "Canon EOS R50":300,
    "Sony A6400":250,
    "Fujifilm X-S10":200
}

#แสดงหัวข้อเว็บไซต์
st.title("📷 เช่ากล้องดิจิทัล")
st.write("ระบบเช่ากล้องดิจิทัลออนไลน์")

st.divider()

#แสดงประเภทกล้อง
st.subheader("ประเภทกล้อง")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("Canon EOS R50")
  st.write("300 บาท/วัน")

with col2:
  st.info("Sony A6400")
  st.write("250 บาท/วัน")

with col3:
  st.info("Fujifilm X-S10")
  st.write("200 บาท/วัน")

st.divider()

#แบบฟอร์มเช่ากล้อง
st.subheader("แบบฟอร์มเช่ากล้อง")
name = st.text_input("ชื่อผู้เช่า")
camera = st.selectbox(
    "เลือกรุ่นกล้อง",
    ["Canon EOS R50","Sony A6400","Fujifilm X-S10"]
)
quantity = st.number_input(
    "จำนวนวันที่เช่า",
    min_value =1,
    max_value =15,
    value =1
)

#คำนวณราคาเช่า
price = prices[camera]
total = price * quantity

st.write("ราคาค่าเช่า: ",price,"บาท/วัน")
st.write("จำนวนวันเช่า: ",quantity,"วัน")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันการเช่า
if st.button("ยืนยันการเช่า"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้เช่า")
  else:
    st.success("เช่ากล้องเรียบร้อยแล้ว!")

    st.subheader("สรุปรายการเช่า")

    st.write("ชื่อผู้ซื้อ:",name)
    st.write("รุ่นกล้อง:",camera)
    st.write("จำนวนวัน:",quantity,"วัน")
    st.write("ราคาต่อวัน:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("DIGITAL CAMERA RENTAL SYSTEM")
