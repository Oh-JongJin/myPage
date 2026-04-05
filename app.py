import streamlit as st
import pandas as pd
import datetime
import os
from github_helper import GitHubHelper

# 페이지 설정
st.set_page_config(page_title="My Personal Workspace", page_icon="🚀", layout="wide")

# CSS 로드
def load_css(is_dark):
    with open("style.css", "r") as f:
        css = f.read()
        if is_dark:
            # 다크 모드 시 루트 변수 덮어쓰기
            css = css.replace(":root {", ":root { /* light */") # disable default
            css = css.replace(".dark-theme {", ":root {") # use dark as root
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

# 다크모드 상단 배치
is_dark = st.sidebar.toggle("🌙 Dark Mode", value=False)
load_css(is_dark)

# 외부 접속용 URL 노출 (있을 경우)
if os.path.exists("data/share_url.txt"):
    with open("data/share_url.txt", "r") as f:
        share_url = f.read().strip()
        st.sidebar.success(f"🌐 외부 접속 중: [{share_url}]({share_url})")

# 데이터 헬퍼 초기화
gh = GitHubHelper()

# 세션 상태 초기화
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

# 방문자 로그 기록 함수
def log_visit(page_name):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"{timestamp},{page_name}\n"
    log_path = "data/visitor_log.csv"
    
    current_content = gh.read_file(log_path) or "Timestamp,Page\n"
    new_content = current_content + log_entry
    gh.write_file(log_path, new_content, f"Log visit to {page_name}")

# --- 네비게이션 ---
st.sidebar.markdown("# 🚀 My Workspace")
menu = st.sidebar.radio("Menu", ["Home", "TODO List", "Text Send", "Posts", "Dashboard (Admin)"])

# --- Home 페이지 ---
if menu == "Home":
    log_visit("Home")
    st.markdown('<div class="hero"><h1>Welcome to My Workspace</h1><p>관리하고, 저장하고, 공유하세요.</p></div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="n-card">
            <h3>📅 TODO</h3>
            <p>오늘의 할 일을 확인하고 관리하세요.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open TODO", key="btn_todo"):
            st.session_state.menu = "TODO List" # Note: st.sidebar.radio doesn't automatically sync this way easily, but for demo
            
    with col2:
        st.markdown("""
        <div class="n-card">
            <h3>✉️ Text Send</h3>
            <p>외부에서 텍스트를 빠르게 전송하고 저장하세요.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Text Send", key="btn_text"):
            pass

    with col3:
        st.markdown("""
        <div class="n-card">
            <h3>📝 posts</h3>
            <p>기록하고 싶은 글을 남기세요.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Posts", key="btn_posts"):
            pass

# --- TODO 페이지 ---
elif menu == "TODO List":
    log_visit("TODO")
    st.title("📅 Daily TODO List")
    
    selected_date = st.date_input("날짜 선택", datetime.date.today())
    date_str = selected_date.strftime("%Y-%m-%d")
    month_str = selected_date.strftime("%Y%m")
    todo_path = f"data/todo_{month_str}.json"
    
    todos_data = gh.load_json(todo_path)
    day_todos = todos_data.get(date_str, [])
    
    st.subheader(f"{date_str}의 할 일")
    
    # 할 일 추가
    new_todo = st.text_input("새로운 할 일 입력")
    if st.button("추가"):
        if new_todo:
            day_todos.append({"task": new_todo, "done": False})
            todos_data[date_str] = day_todos
            gh.save_json(todo_path, todos_data)
            st.rerun()

    # 할 일 목록 표시
    if not day_todos:
        st.info("할 일이 없습니다.")
    else:
        for i, todo in enumerate(day_todos):
            col_check, col_text, col_del = st.columns([0.1, 0.8, 0.1])
            is_done = col_check.checkbox("", value=todo["done"], key=f"todo_{i}")
            if is_done != todo["done"]:
                day_todos[i]["done"] = is_done
                todos_data[date_str] = day_todos
                gh.save_json(todo_path, todos_data)
                st.rerun()
            col_text.write(f"~~{todo['task']}~~" if is_done else todo["task"])
            if col_del.button("🗑️", key=f"del_{i}"):
                day_todos.pop(i)
                todos_data[date_str] = day_todos
                gh.save_json(todo_path, todos_data)
                st.rerun()

# --- Text Send 페이지 ---
elif menu == "Text Send":
    log_visit("Text Send")
    st.title("✉️ Quick Text Storage")
    
    clipboard_path = "data/clipboard.txt"
    
    text_to_save = st.text_area("보낼 내용을 입력하세요", height=200)
    if st.button("전송 (Send)"):
        if text_to_save:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            entry = f"\n--- {timestamp} ---\n{text_to_save}\n"
            current_content = gh.read_file(clipboard_path) or ""
            gh.write_file(clipboard_path, current_content + entry, "Append to clipboard")
            st.success("내용이 저장되었습니다.")
            st.rerun()
            
    st.divider()
    st.subheader("저장된 기록")
    saved_content = gh.read_file(clipboard_path)
    if saved_content:
        st.text_area("전체 기록", saved_content, height=300, disabled=True)
        st.download_button("내용 다운로드", saved_content, file_name="clipboard.txt")
    else:
        st.info("저장된 내용이 없습니다.")

# --- Posts 페이지 ---
elif menu == "Posts":
    log_visit("Posts")
    st.title("📝 Markdown Posts")
    
    post_tab1, post_tab2 = st.tabs(["글 목록", "새 글 작성"])
    
    with post_tab1:
        post_files = gh.list_files("posts")
        if not post_files:
            st.info("작성된 글이 없습니다.")
        else:
            for pf in post_files:
                filename = os.path.basename(pf)
                if filename.endswith(".md"):
                    content = gh.read_file(pf)
                    title = filename.replace(".md", "")
                    with st.expander(f"📖 {title}"):
                        st.markdown(content)
                        if st.button(f"삭제 ({title})", key=f"del_post_{title}"):
                            # 실제 PyGithub는 파일 삭제 API가 필요하지만 로컬에서는 os.remove 가능
                            # 이 설계상으로는 삭제 기능을 간단히 파일 내용 비우기나 수동 관리로 대체할 수 있음
                            # 여기서는 로컬 삭제만 시연
                            if not gh.use_github:
                                os.remove(pf)
                                st.rerun()

    with post_tab2:
        post_title = st.text_input("제목")
        post_content = st.text_area("내용 (Markdown 지원)", height=400)
        if st.button("저장하기"):
            if post_title and post_content:
                path = f"posts/{post_title}.md"
                gh.write_file(path, post_content, f"Create post: {post_title}")
                st.success("포스트가 저장되었습니다.")
                st.rerun()

# --- Dashboard 페이지 ---
elif menu == "Dashboard (Admin)":
    if not st.session_state.authenticated:
        st.title("🔐 Admin Area")
        password = st.text_input("비밀번호", type="password")
        # 실제로는 st.secrets["admin"]["password"] 사용
        correct_password = "admin123" # Mock password
        if "admin" in st.secrets:
            correct_password = st.secrets["admin"]["password"]
            
        if st.button("Login"):
            if password == correct_password:
                st.session_state.authenticated = True
                st.rerun()
            else:
                st.error("비밀번호가 틀렸습니다.")
    else:
        log_visit("Dashboard")
        st.title("📊 Admin Dashboard")
        if st.sidebar.button("Logout"):
            st.session_state.authenticated = False
            st.rerun()

        # 접속자 통계
        st.subheader("방문자 트렌드")
        log_path = "data/visitor_log.csv"
        log_content = gh.read_file(log_path)
        if log_content:
            from io import StringIO
            df = pd.read_csv(StringIO(log_content))
            df['Timestamp'] = pd.to_datetime(df['Timestamp'])
            df['Date'] = df['Timestamp'].dt.date
            visit_counts = df.groupby('Date').count()['Page']
            st.line_chart(visit_counts)
            st.write("최근 방문 로그", df.tail(10))
        else:
            st.info("로그 데이터가 없습니다.")

        st.divider()
        st.subheader("💡 AI Insight (Analysis)")
        st.info("저장된 텍스트와 할 일 데이터를 분석하여 리포트를 생성합니다.")
        if st.button("분석 실행"):
            # Placeholder for AI Analysis
            st.write("**이번 주 주요 키워드:** 업무 효율성, 개인 프로젝트, 지연된 할 일")
            st.markdown("- **요약:** 이번 주는 주로 개발 환경 구축에 많은 시간을 할애했습니다. 텍스트 저장소의 활용 빈도가 높습니다.")
