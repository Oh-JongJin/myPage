import subprocess
import time
import os
import re

def main():
    print("🚀 외부 접속용 Tunnel을 생성 중입니다 (Serveo)...")
    # serveo.net을 이용한 터널링
    cmd = ["ssh", "-R", "80:localhost:8501", "serveo.net"]
    
    process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, stdin=subprocess.PIPE)
    
    share_url = None
    start_time = time.time()
    
    # 처음 몇 줄에서 URL 추출
    while time.time() - start_time < 30:
        line = process.stdout.readline()
        if not line:
            break
        print(f"Log: {line.strip()}")
        
        # URL 형태 매칭 (예: https://xxxxx.serveousercontent.com)
        match = re.search(r'https?://[a-zA-Z0-9.-]+\.serveousercontent\.com', line)
        if match:
            share_url = match.group(0)
            print(f"\n✅ 외부 접속 주소 생성 완료: {share_url}")
            os.makedirs("data", exist_ok=True)
            with open("data/share_url.txt", "w") as f:
                f.write(share_url)
            break
            
    if not share_url:
        print("\n❌ URL 생성 실패. 다시 시도하거나 로그를 확인해 주세요.")
    else:
        print("\n이 창을 닫으면 접속이 종료됩니다. (Ctrl+C로 종료)")
        try:
            while True:
                line = process.stdout.readline()
                if not line: break
                # Keep alive or log output
        except KeyboardInterrupt:
            process.terminate()
            if os.path.exists("data/share_url.txt"):
                os.remove("data/share_url.txt")
            print("\n🛑 접속을 종료합니다.")

if __name__ == "__main__":
    main()
