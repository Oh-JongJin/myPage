import os
import json
import base64
from github import Github
from github import GithubException
import streamlit as st

class GitHubHelper:
    def __init__(self):
        self.use_github = False
        try:
            # Streamlit secrets에서 정보 가져오기
            if "github" in st.secrets:
                self.token = st.secrets["github"]["token"]
                self.repo_name = st.secrets["github"]["repo"]
                self.branch = st.secrets["github"].get("branch", "main")
                self.g = Github(self.token)
                self.repo = self.g.get_repo(self.repo_name)
                self.use_github = True
        except Exception:
            pass
        
        # 로컬 폴더 초기화
        self.local_data_dir = "data"
        self.local_posts_dir = "posts"
        os.makedirs(self.local_data_dir, exist_ok=True)
        os.makedirs(self.local_posts_dir, exist_ok=True)

    def read_file(self, path):
        if self.use_github:
            try:
                content = self.repo.get_contents(path, ref=self.branch)
                return base64.b64decode(content.content).decode("utf-8")
            except GithubException as e:
                if e.status == 404:
                    return None
                raise e
        
        # Local fallback
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                return f.read()
        return None

    def write_file(self, path, content, message="Update file via Streamlit"):
        if self.use_github:
            try:
                try:
                    contents = self.repo.get_contents(path, ref=self.branch)
                    self.repo.update_file(path, message, content, contents.sha, branch=self.branch)
                except GithubException as e:
                    if e.status == 404:
                        self.repo.create_file(path, message, content, branch=self.branch)
                    else:
                        raise e
                return True
            except Exception as e:
                st.error(f"GitHub Write Error: {e}")
                return False
        
        # Local fallback
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return True

    def list_files(self, directory):
        if self.use_github:
            try:
                contents = self.repo.get_contents(directory, ref=self.branch)
                return [c.path for c in contents if c.type == "file"]
            except GithubException:
                return []
        
        # Local fallback
        if os.path.exists(directory):
            return [os.path.join(directory, f) for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
        return []

    def save_json(self, path, data):
        return self.write_file(path, json.dumps(data, indent=2, ensure_ascii=False))

    def load_json(self, path):
        content = self.read_file(path)
        if content:
            return json.loads(content)
        return {}
