import streamlit as st
from datetime import datetime
import os

# 파일명 설정
FILE_NAME = "book_records.txt"

st.title("독서 기록장")

# [인터페이스] 입력창 [cite: 7]
title = st.text_input("책 제목")
author = st.text_input("저자명")
review = st.text_area("한줄 감상")

# [기능] 기록 추가 및 TXT 저장 [cite: 9]
if st.button("기록 추가하기"):
    if title and author and review:
        date_str = datetime.now().strftime("%Y-%m-%d")
        # 형식: 책제목/ 이름/ 날짜/ 감상 [cite: 10]
        new_record = f"{title}/ {author}/ {date_str}/ {review}\n"
        
        # 최근 기록이 맨 위에 오도록 저장 [cite: 8]
        old_data = ""
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r", encoding="utf-8") as f:
                old_data = f.read()
        
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            f.write(new_record + old_data)
        st.success("저장되었습니다.")

st.divider()

# [기능] 저장된 내용 출력 [cite: 10]
st.subheader("도서 기록 목록")
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        for line in f:
            data = line.strip().split("/")
            if len(data) == 4:
                st.write(f"**{data[0]}** | {data[1]} ({data[2]})")
                st.info(data[3])