# Streamlit Community Cloud 배포 가이드

## 📝 준비물

1. GitHub 계정 (없으면 https://github.com 에서 무료 가입)
2. 다운로드한 파일들:
   - `app.py`
   - `requirements.txt`
   - `README.md`
   - `.gitignore`

## 🚀 단계별 배포 방법

### 1단계: GitHub 리포지토리 생성 (5분)

1. **GitHub 접속**
   - https://github.com 접속
   - 로그인

2. **새 리포지토리 생성**
   - 우측 상단 `+` 버튼 클릭 → "New repository" 선택
   - 또는 https://github.com/new 직접 접속

3. **리포지토리 설정**
   ```
   Repository name: forklift-regulation-guide
   Description: 지게차 체인→벨트 변경 한국 법규 가이드
   Public 선택 (무료)
   "Add a README file" 체크 해제
   ```

4. **리포지토리 생성**
   - "Create repository" 버튼 클릭

### 2단계: 파일 업로드 (3분)

**방법 1: 웹에서 직접 업로드 (쉬움)**

1. 생성된 리포지토리 페이지에서 "uploading an existing file" 클릭
2. 다음 파일들을 드래그&드롭:
   - `app.py`
   - `requirements.txt`
   - `README.md`
   - `.gitignore`
3. 하단에 커밋 메시지 입력: "Initial commit"
4. "Commit changes" 클릭

**방법 2: Git 사용 (터미널 사용 가능한 경우)**

```bash
# 파일들이 있는 폴더로 이동
cd /path/to/your/files

# Git 초기화
git init

# 파일 추가
git add app.py requirements.txt README.md .gitignore

# 커밋
git commit -m "Initial commit"

# GitHub 리포지토리 연결 (YOUR-USERNAME을 본인 GitHub 아이디로 변경)
git remote add origin https://github.com/YOUR-USERNAME/forklift-regulation-guide.git

# 푸시
git branch -M main
git push -u origin main
```

### 3단계: Streamlit Community Cloud 배포 (5분)

1. **Streamlit 접속**
   - https://share.streamlit.io 접속
   - "Sign in with GitHub" 클릭
   - GitHub 계정으로 로그인
   - 권한 승인 (처음 한 번만)

2. **새 앱 배포**
   - "New app" 버튼 클릭
   
3. **배포 설정**
   ```
   Repository: YOUR-USERNAME/forklift-regulation-guide
   Branch: main
   Main file path: app.py
   App URL (optional): forklift-guide (원하는 이름)
   ```

4. **배포 시작**
   - "Deploy!" 클릭
   - 배포 진행 상황 모니터링 (2-5분 소요)

5. **배포 완료**
   - 배포 성공 시 URL이 표시됩니다
   - 예: `https://forklift-guide.streamlit.app`
   - 이 URL을 누구에게나 공유 가능!

## ✅ 배포 확인

배포가 완료되면:
- 웹 브라우저에서 앱 URL 접속
- 모든 기능이 정상 작동하는지 확인
- 다양한 기기(모바일, 태블릿)에서 테스트

## 🔄 앱 업데이트 방법

앱 코드를 수정하고 싶으면:

1. GitHub 리포지토리에서 파일 수정
   - 파일 클릭 → 연필 아이콘(Edit) 클릭
   - 코드 수정
   - "Commit changes" 클릭

2. Streamlit이 자동으로 재배포
   - 보통 1-2분 내 업데이트 반영

## 📱 URL 공유

배포 완료 후:
- URL을 이메일, 카카오톡 등으로 공유
- QR 코드 생성도 가능
- 누구나 브라우저에서 바로 접속 가능

## 💰 비용

**완전 무료!**
- Streamlit Community Cloud는 무료
- Public 앱 무제한 배포 가능
- 대역폭 제한 관대함

## 🆘 문제 해결

### 배포 실패 시

1. **에러 로그 확인**
   - Streamlit Cloud 대시보드에서 "Logs" 확인
   - 에러 메시지 읽기

2. **흔한 문제들**
   - `requirements.txt` 오타: 패키지 이름 확인
   - 파일 경로 오류: `app.py`가 리포지토리 루트에 있는지 확인
   - 문법 오류: 로컬에서 먼저 `streamlit run app.py` 테스트

3. **재배포**
   - Streamlit Cloud 대시보드에서 "Reboot" 클릭

### 앱이 느릴 때

- 무료 플랜은 리소스가 제한적
- 동시 접속자가 많으면 느려질 수 있음
- 큰 데이터나 복잡한 연산은 피하기

## 📧 지원

문제가 해결되지 않으면:
- Streamlit 공식 포럼: https://discuss.streamlit.io
- GitHub Issues: 리포지토리에서 이슈 생성

## 🎉 완료!

축하합니다! 이제 전문적인 웹 앱을 무료로 배포했습니다.

**다음 단계:**
1. 앱 URL을 동료들과 공유
2. 피드백 수집
3. 필요시 기능 추가 및 업데이트

**예시 URL:**
`https://forklift-guide.streamlit.app`
