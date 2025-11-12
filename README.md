# 지게차 체인→벨트 변경 가이드

한국에서 지게차 리프팅 체인을 폴리우레탄 타이밍벨트로 교체하는 것에 대한 법규 및 실행 가능성 종합 분석 웹 애플리케이션입니다.

## 🚀 Streamlit Community Cloud 배포 방법

### 1단계: GitHub 리포지토리 생성

1. [GitHub](https://github.com)에 로그인
2. 새 리포지토리 생성 (예: `forklift-regulation-guide`)
3. 다음 파일들을 업로드:
   - `app.py`
   - `requirements.txt`
   - `README.md` (선택사항)

### 2단계: Streamlit Community Cloud 설정

1. [share.streamlit.io](https://share.streamlit.io)에 접속
2. GitHub 계정으로 로그인
3. "New app" 클릭
4. 다음 정보 입력:
   - **Repository:** 방금 생성한 GitHub 리포지토리 선택
   - **Branch:** `main` (또는 `master`)
   - **Main file path:** `app.py`
   - **App URL:** 원하는 URL (예: `forklift-guide`)

5. "Deploy!" 클릭

### 3단계: 배포 완료

- 배포는 보통 2-5분 소요됩니다
- 배포 완료 후 공유 가능한 URL이 생성됩니다
- URL 형식: `https://[your-app-name].streamlit.app`

## 📋 주요 기능

### 1. 개요
- 법규상 현황 요약
- 기술적 실행 가능성
- 예상 소요 시간 및 비용

### 2. 법규 현황
- 산업안전보건기준에 관한 규칙
- 건설기계관리법
- KC 인증
- 법적 리스크 분석

### 3. 승인 절차
- OEM 공급 경로 (형식승인)
- 사후 개조 경로 (구조변경승인)
- 단계별 프로세스 및 비용

### 4. 기술 기준
- 국제 표준 vs 한국 현실
- 폴리우레탄 타이밍벨트 특성
- 장점 및 과제

### 5. 시장 진입 전략
- 18-30개월 로드맵
- 5단계 실행 전략
- 타임라인 시각화

### 6. 비용 계산기
- OEM vs 사후 개조 비용 비교
- 장비 수량별 비용 계산
- 인터랙티브 차트

### 7. 실행 체크리스트
- 6개 카테고리별 체크리스트
- 진행률 추적
- 필수 항목 표시

## 🔧 로컬 실행 방법

```bash
# 패키지 설치
pip install -r requirements.txt

# 앱 실행
streamlit run app.py
```

브라우저에서 `http://localhost:8501` 접속

## 📞 긴급 연락처

- **KOSHA:** 1544-3089
- **KCESI:** 02-588-6541

## ⚠️ 중요 고지사항

이 가이드는 정보 제공 목적으로만 제공됩니다. 실제 프로젝트 진행 전 반드시:
1. 규제 당국과 공식 협의
2. 전문 법률 자문
3. 기술사 등 전문가 참여

사전 규제 명확화 없이는 진행하지 마십시오.

## 📝 라이센스

이 프로젝트는 정보 제공 목적으로만 사용됩니다.

## 🔄 업데이트

최종 업데이트: 2025년 11월
