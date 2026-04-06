# 🚀 My Personal Workspace

Neumorphism 스타일의 세련된 UI를 갖춘 개인용 워크스페이스 웹 애플리케이션입니다. 일정 관리, 텍스트 저장, 포스트 작성을 하나의 플랫폼에서 관리하세요.

## 🚀 최근 업데이트 (Latest Updates)
- **홈 화면 UI 개편**: 메인 화면의 섹션을 대형 뉴모피즘 카드형 버튼(280px)으로 변경하여 직관적인 조작성을 제공합니다.
- **네비게이션 동기화 안정화**: 홈 카드 클릭 시 발생하는 Streamlit 위젯 렌더링 에러(`StreamlitAPIException`)를 콜백(`on_click`) 기반 라우팅으로 완벽히 해결했습니다.
- **다크/라이트 모드 가독성 향상**: 라이트 모드 전환 시 일부 텍스트와 비활성화 텍스트(Disabled textarea)가 보이지 않는 현상을 수정했습니다. 사이드바 색상 연동도 개선되었습니다.

## ✨ 주요 기능

- **📅 Daily TODO**: 날짜별 할 일을 체크리스트 형태로 관리 (JSON 기반 저장).
- **✉️ Text Send**: 외부 기기에서 텍스트를 빠르게 전송하고 누적 기록을 확인/다운로드.
- **📝 Markdown Posts**: 마크다운 에디터를 이용한 글쓰기 및 게시판 기능.
- **📊 Admin Dashboard**: 방문자 통계 시각화 및 데이터 분석 리포트 (패스워드 보호).
- **🌙 Dark Mode**: 실시간 테마 전환이 가능한 뉴모피즘 다크 모드 지원.

## 🛠️ 기술 스택

- **Frontend/Backend**: Python, Streamlit
- **Styling**: Custom CSS (Neumorphism UI)
- **Data Storage**: GitHub API (PyGithub) via Streamlit Secrets
- **Data Analysis**: Pandas

## 🚀 시작하기 (배포 방법)

1. 이 저장소를 본인의 GitHub 계정으로 Fork 또는 복제합니다.
2. [Streamlit Cloud](https://share.streamlit.io/)에 접속하여 저장소를 연결합니다.
3. `Settings > Secrets` 메뉴에 필요한 환경 변수를 설정합니다.

## 📄 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다.
