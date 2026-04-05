# Streamlit Cloud 배포 상세 가이드

이 가이드는 로컬에서 개발한 워크스페이스를 GitHub에 업로드하고, Streamlit Cloud에 배포하는 과정을 담고 있습니다.

## 1단계: GitHub 저장소 업로드 준비

터미널에서 `myPage` 폴더로 이동한 후 다음 명령어를 순서대로 입력하세요.

```bash
# Git 초기화
git init

# 모든 파일 추가 ( .gitignore에 의해 비밀번호 파일은 제외됨)
git add .

# 첫 커밋
git commit -m "Initial commit for Personal Workspace"

# GitHub 저장소 연결 (본인의 저장소 주소로 변경하세요)
# 예: git remote add origin https://github.com/사용자아이디/저장소이름.git
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# 코드 업로드
git push -u origin main
```

---

## 2단계: Streamlit Cloud 설정

1.  [share.streamlit.io](https://share.streamlit.io/)에 접속하여 GitHub 계정으로 로그인합니다.
2.  **'New app'** 버튼을 누릅니다.
3.  방금 업로드한 리포지토리를 선택하고, Main file path에 `app.py`를 입력합니다.
4.  **'Advanced settings...'**를 클릭합니다.
5.  **'Secrets'** 입력 칸에 아래의 내용을 복사하여 붙여넣습니다. (개별 정보는 본인에 맞춰 수정하세요)

### 📋 Secrets 복사 양식
```toml
[admin]
password = "admin123" # 대시보드 진입 비밀번호

[github]
token = "your_github_personal_access_token" # GitHub 토큰
repo = "YOUR_USERNAME/YOUR_REPO_NAME" # 예: jj/my-workspace
branch = "main"

# AI 기능을 사용하려면 아래 키도 추가하세요.
# OPENAI_API_KEY = "sk-..."
# GEMINI_API_KEY = "..."
```

---

## 3단계: 배포 완료 및 URL 확인

설정을 마친 후 **'Deploy!'** 버튼을 누르면 약 1~2분 후 배포가 완료됩니다. 우측 하단의 `Settings` 메뉴에서 `App URL`을 확인하여 `*.streamlit.app` 형태의 깔끔한 주소를 얻을 수 있습니다.

> [!TIP]
> 배포 후 GitHub 코드나 `style.css`를 수정하여 Push하면, Streamlit Cloud가 이를 자동으로 감지하여 즉시 업데이트합니다.
