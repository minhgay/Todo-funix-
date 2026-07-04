# Thu vien
import streamlit as st
# import plotly.express as px
from datetime import date

# module tự viết
from database import init, add_tk, get_tk

# Database
init()

# Giao dien
st.set_page_config(page_title="Quản Lý Công Việc", layout="wide")
st.markdown("<h1 style='text-align: center; color: #4CAF50;'>Quản Lý Công Việc</h1>", unsafe_allow_html=True)
st.divider()

# Chia cac Tabs
tab1, tab2 = st.tabs(["Danh sách & Lọc", "Thêm mới"])

# Lấy dữ liệu
df = get_tk()

with tab1:
    st.subheader("DS công việc")
    if not df.empty:
        # Tính năng Lọc dữ liệu
        f_status = st.radio("Lọc theo trạng thái:", ["Tất cả", "Chưa làm", "Đang làm", "Xong"], horizontal=True)

        if f_status == "Tất cả":
            display_df = df
        else:
            display_df = df[df['status'] == f_status]

        st.dataframe(display_df, use_container_width=True, hide_index=True)
    else:
        st.info("Chưa có công việc nào! Hãy 'Thêm mới'.")

with tab2:
    st.subheader("Tạo công việc mới:")
    with st.form('form_add'):
        c1, c2 = st.columns(2)
        name = c1.text_input('Tên công việc (*)')
        user = c1.text_input('Người phụ trách')
        dt = c2.date_input('Hạn chót', date.today())
        stat = c2.selectbox('Trạng thái', ['Chưa làm', 'Đang làm', 'Xong'])
        note = st.text_area('Ghi chú')

        if st.form_submit_button('Lưu Công Việc'):
            if name:
                add_tk(name, stat, dt, user, note)
                # backup
                #with st.spinner('Đang đồng bộ lên Google Drive...'):
                    #backup_db()

                st.success('Đã lưu và đồng bộ dữ liệu thành công!')
                st.rerun()  # Cập nhật ngay lập tức
            else:
                st.error('Vui lòng nhập tên công việc!')


st.sidebar.write('SP được xây dựng bởi ...')
