import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# 페이지 설정
st.set_page_config(
    page_title="지게차 체인→벨트 변경 가이드",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 커스텀 CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f2937;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #4b5563;
        margin-bottom: 2rem;
    }
    .warning-box {
        background-color: #fef3c7;
        border-left: 4px solid #f59e0b;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .danger-box {
        background-color: #fee2e2;
        border-left: 4px solid #ef4444;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .success-box {
        background-color: #d1fae5;
        border-left: 4px solid #10b981;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .info-box {
        background-color: #dbeafe;
        border-left: 4px solid #3b82f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .metric-card {
        background-color: #f9fafb;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border: 1px solid #e5e7eb;
    }
    .stButton>button {
        width: 100%;
    }
</style>
""", unsafe_allow_html=True)

# 세션 스테이트 초기화
if 'checklist' not in st.session_state:
    st.session_state.checklist = {}

# 사이드바 네비게이션
st.sidebar.title("🏗️ 지게차 체인→벨트")
st.sidebar.markdown("**한국 법규 가이드**")
st.sidebar.markdown("---")

menu = st.sidebar.radio(
    "섹션 선택",
    ["📋 개요", "⚖️ 법규 현황", "✅ 승인 절차", "🔬 기술 기준", 
     "📈 시장 진입 전략", "💰 비용 계산기", "📝 실행 체크리스트"]
)

st.sidebar.markdown("---")
st.sidebar.info("**최종 업데이트:** 2025년 11월")
st.sidebar.markdown("---")
st.sidebar.markdown("### 긴급 연락처")
st.sidebar.markdown("**KOSHA:** 1544-3089")
st.sidebar.markdown("**KCESI:** 02-588-6541")

# 메인 컨텐츠
if menu == "📋 개요":
    st.markdown('<p class="main-header">지게차 체인의 타이밍벨트 변경</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">한국 법규 및 실행 가능성 종합 분석</p>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="warning-box">
        <h3>⚠️ 핵심 요약</h3>
        <p>한국에서 지게차 리프팅 체인을 폴리우레탄 타이밍벨트로 교체하는 것은 
        <strong>법적으로 명시적 금지는 없으나 규제적 사각지대에 있어 높은 법적 리스크</strong>를 동반합니다.</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### ❌ 법규상 현황")
        st.markdown("""
        - 명시적 금지 없음
        - 명시적 허용 없음
        - 승인 경로 불명확
        - 고위험 규제 사각지대
        """)
    
    with col2:
        st.markdown("#### ✅ 기술적 실행 가능성")
        st.markdown("""
        - ISO 5:1 안전계수 충족 가능
        - 탄소섬유 강화 벨트 존재
        - 포괄적 시험 필요
        - 한국 시장 선례 없음
        """)
    
    st.markdown("---")
    
    col3, col4 = st.columns(2)
    
    with col3:
        st.markdown("#### 🕐 OEM 공급 경로")
        st.metric("소요 기간", "18-30개월")
        st.metric("초기 투자", "1억-2.5억원")
    
    with col4:
        st.markdown("#### 🔧 사후 개조 경로")
        st.metric("소요 기간", "3-6개월 + α")
        st.metric("초기 투자", "5천만-1억원 + 장비당")
    
    st.markdown("---")
    
    st.markdown("""
    <div class="info-box">
        <h3>🚀 즉시 조치 사항</h3>
        <ol>
            <li><strong>KOSHA(1544-3089)</strong>와 <strong>KCESI(02-588-6541)</strong>에 예비 회의 일정 잡기</li>
            <li><strong>국토교통부</strong>에 적용 가능한 표준 및 절차에 대한 서면 지침 요청</li>
            <li>국제 표준 및 승인에 대한 조사 수행</li>
            <li>전문 한국 규제 컨설턴트 참여</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)

elif menu == "⚖️ 법규 현황":
    st.markdown('<p class="main-header">법규 현황 분석</p>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="warning-box">
        <h3>규제상 명확한 사각지대</h3>
        <p>한국의 지게차 관련 법규는 체인을 벨트로 교체하는 것에 대해 
        <strong>아무런 언급이 없습니다</strong>. 이는 단순한 규제 공백이 아니라, 
        산업 혁신과 안전 규제 사이의 구조적 긴장을 보여줍니다.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # 산업안전보건기준
    with st.expander("📜 산업안전보건기준에 관한 규칙 (제178-183조)", expanded=True):
        st.markdown("**설명:** 지게차의 안전요건을 규정하지만 리프팅 기구의 구체적 소재나 방식은 명시하지 않음")
        st.markdown("**주요 이슈:**")
        st.markdown("""
        - 일일 점검 항목으로 "체인 점검" 요구
        - 규범적(체인만 사용 가능)인지 설명적(리프팅 장치 의미)인지 불분명
        """)
    
    # 건설기계관리법
    with st.expander("🏗️ 건설기계관리법 (제18-22조) ⚠️", expanded=True):
        st.markdown("**설명:** 형식승인 및 구조변경 요건 규정")
        st.markdown("**주요 이슈:**")
        st.markdown("""
        - ⚠️ 리프팅 체인이 **"주요구조부"**인지 **"작업장치"**인지 법령상 불명확
        - 시행규칙 제42조: 8개 구조변경 범주 열거하나 소재 변경 해당 여부 미규정
        - 보수적 해석: 구조변경승인 필요
        - 자유주의적 해석: 기능 사양 유지 시 유지보수로 간주 가능
        """)
        st.warning("**이 법령이 가장 큰 불확실성의 원인입니다.**")
    
    # KC 인증
    with st.expander("✓ KC 인증 (전기용품 및 생활용품 안전관리법)"):
        st.markdown("**설명:** 지게차 기계 부품에 적용되지 않음")
        st.markdown("**주요 이슈:**")
        st.markdown("""
        - KC 인증 대상에 리프팅 체인/타이밍벨트 미포함
        - 산업용 기계 부품에 대한 포괄적 프레임워크 부재
        """)
    
    st.markdown("---")
    
    st.markdown("""
    <div class="danger-box">
        <h3>⚠️ 법규 침묵의 실질적 의미</h3>
        <p><strong>1. 명시적 금지가 없어도 법적 허용을 의미하지 않음</strong></p>
        <p><strong>2. 승인 경로가 불명확하여 혁신이 억제됨</strong></p>
        <p><strong>3. 사고 발생 시 다층적 법적 책임 노출:</strong></p>
        <ul>
            <li>• 산업안전보건법 위반: 형사처벌 가능</li>
            <li>• 건설기계관리법 위반: 최대 300만원 벌금, 등록 취소</li>
            <li>• 중대재해처벌법: 최대 징역 7년 또는 벌금 1억원</li>
            <li>• 보험 보상 무효화 및 민사 제조물책임 가능</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

elif menu == "✅ 승인 절차":
    st.markdown('<p class="main-header">승인 절차</p>', unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["🏭 OEM 공급 경로", "🔧 사후 개조 경로"])
    
    with tab1:
        st.markdown("### 형식승인 절차")
        st.info("""
        새로운 제품으로 벨트 시스템을 탑재한 지게차를 생산하려면 **형식승인(型式承認)** 절차를 거쳐야 합니다.
        한국교통안전공단(KOTSA) 또는 대한건설기계안전관리원(KCESI)을 통해 진행되며, 
        일회성 승인으로 동일 모델의 대량 생산이 가능합니다.
        """)
        
        st.markdown("#### 단계별 프로세스")
        
        steps = [
            ("1", "사전 상담", "1-2주", "KOTSA/KCESI와 개념 설계 논의"),
            ("2", "설계 문서 준비", "4-8주", "형식승인 신청서, 제원표, 상세 도면, 안전계수 분석 등"),
            ("3", "안전성능시험", "6-12주", "하중시험, 피로시험, 고장 모드 분석, 환경시험"),
            ("4", "생산체계 심사", "2-4주", "제조 시설 및 품질관리 체계 평가"),
            ("5", "제품심사", "2-4주", "최종 제품 검증"),
            ("6", "형식승인서 발급", "1-2주", "승인 완료 및 대량 생산 가능")
        ]
        
        for step, title, duration, desc in steps:
            col1, col2 = st.columns([1, 5])
            with col1:
                st.markdown(f"### {step}")
            with col2:
                st.markdown(f"**{title}** `{duration}`")
                st.markdown(f"_{desc}_")
            st.markdown("---")
        
        st.markdown("#### 💰 총 소요 기간 및 비용")
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("총 소요 기간", "4-6개월")
        with col2:
            st.metric("초기 투자 비용", "1억-2.5억원")
        
        st.markdown("""
        **비용 세부사항:**
        - 형식승인 수수료: 57만원
        - 시험비: 500-2,000만원
        - 엔지니어링: 5,000만-1억원
        - 프로토타입: 3,000-8,000만원
        """)
    
    with tab2:
        st.markdown("### 구조변경승인 및 검사 절차")
        st.warning("""
        기존 지게차의 체인을 벨트로 교체하는 것은 **구조변경승인 및 검사** 절차를 따릅니다.
        초기 승인 후에도 **각 개조된 장비마다 개별 검사가 필요**합니다.
        """)
        
        st.markdown("#### 단계별 프로세스")
        
        steps = [
            ("1", "엔지니어링 타당성 연구", "2-4주", "기술적 실행 가능성 분석"),
            ("2", "프로토타입 개발 및 시험", "8-16주", "테스트용 개조 시스템 제작 및 검증"),
            ("3", "기술 문서 패키지 준비", "진행 중", "신청서, 제원대비표, 개조 도면, 시험 보고서 등"),
            ("4", "규제 협의", "2-4주", "당국과의 사전 협의 및 승인 경로 확인"),
            ("5", "대표 장비 승인", "3-6개월", "초기 구조변경 승인 획득"),
            ("6", "각 장비별 설치 및 검사", "장비당 1-3일", "개별 지게차마다 설치, 검사, 승인 필요 ⚠️")
        ]
        
        for step, title, duration, desc in steps:
            col1, col2 = st.columns([1, 5])
            with col1:
                st.markdown(f"### {step}")
            with col2:
                st.markdown(f"**{title}** `{duration}`")
                st.markdown(f"_{desc}_")
            st.markdown("---")
        
        st.error("""
        **⚠️ 가장 큰 장애: 확장성 부족**
        
        각 장비마다 소유자가 다음 절차를 반복해야 합니다:
        - 구조변경검사 신청
        - 설치 후 물리적 검사
        - 구조변경검사증명서 발급
        - 건설기계 등록증 갱신
        """)
        
        st.markdown("#### 💰 비용 구조")
        
        cost_data = {
            "항목": ["초기 엔지니어링/시험", "구조변경승인", "장비당 검사비", "장비당 설치 노무비", "프로그램 개발 총비용"],
            "비용": ["2,000-5,000만원", "29만원", "5-20만원", "50-200만원", "2,500-6,000만원"]
        }
        df = pd.DataFrame(cost_data)
        st.table(df)
        
        st.caption("+ 이후 각 장비당 추가 비용")
    
    st.markdown("---")
    
    st.markdown("""
    <div class="success-box">
        <h3>✅ 권장 우선순위: OEM 경로</h3>
        <p><strong>OEM 경로로 시작하는 것을 강력히 권장하는 이유:</strong></p>
        <ul>
            <li>• 형식승인은 동일 모델에 대해 일회성 → 대량 생산 가능</li>
            <li>• 기술의 안전성과 성능을 입증하는 선례 생성</li>
            <li>• OEM 승인 후 개조 시장 진입이 더 용이</li>
            <li>• 규제 위험이 소유자가 아닌 제조업체에 집중</li>
            <li>• 시장 인식이 더 좋음 (신제품 vs 개조)</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

elif menu == "🔬 기술 기준":
    st.markdown('<p class="main-header">기술 기준</p>', unsafe_allow_html=True)
    
    st.markdown("### 국제 표준 vs 한국 현실")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 🌍 국제 표준")
        st.success("""
        - **ISO 3691:** 최소 5:1 안전계수
        - **BS EN 16307:** 지게차 리프팅 표준
        - **유럽 기계 지침:** 최소 4:1
        - **성능 기반 접근:** 설계 자유도 높음
        """)
    
    with col2:
        st.markdown("#### 🇰🇷 한국 현실")
        st.warning("""
        - **특정 KS 표준:** 명시적으로 확인 안 됨
        - **규범적 접근:** 특정 구성요소 요구
        - **산안법:** "체인" 언급하나 해석 불명확
        - **설계 자유도:** 제한적
        """)
    
    st.info("""
    **핵심 차이점:** 한국 규정은 "무엇을 사용해야 하는가"를 규정하는 반면, 
    국제 표준은 "어떤 성능을 달성해야 하는가"에 초점을 맞춤
    """)
    
    st.markdown("---")
    
    st.markdown("### 폴리우레탄 타이밍벨트의 기술적 실행 가능성")
    
    st.markdown("#### 재료 특성")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("극한 인장강도", "높음", help="스틸/아라미드 섬유 강화")
    with col2:
        st.metric("신장율", "<1-2%", help="탄소섬유: <1%, 스틸: <2%")
    with col3:
        st.metric("온도 범위", "-54~85°C")
    with col4:
        st.metric("내화학성", "우수", help="오일·그리스·화학물질")
    
    st.markdown("#### ✅ 체인 대비 벨트의 장점")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        - ✓ 무게 감소 (복합재 풀리)
        - ✓ 소음 감소 (형합 전동)
        - ✓ 유지보수 감소 (무윤활)
        """)
    
    with col2:
        st.markdown("""
        - ✓ 진동 감소 (정밀 위치)
        - ✓ 부식 저항성 향상
        """)
    
    st.markdown("#### ⚠️ 지게차 리프팅 응용의 과제")
    
    st.warning("""
    - 벨트는 일반적으로 수평 전동에 사용, 수직 리프팅은 더 높은 인장 하중
    - 체인은 육안 점검 용이, 벨트 마모는 감지 어려움
    - 고장 모드 차이: 체인은 점진적, 벨트는 갑작스러울 수 있음
    - 필요 안전계수 5:1 충족 필요
    """)
    
    st.markdown("---")
    
    st.markdown("""
    <div class="success-box">
        <h3>기술적 실행 가능성 평가: 신중하게 낙관적</h3>
        <p>적절하게 설계된 탄소섬유 강화 폴리우레탄 벨트는 지게차 리프팅 응용 분야의 강도 요건을 충족할 수 있습니다.</p>
        <p><strong>필요 조건:</strong></p>
        <ul>
            <li>✓ 정격 하중의 5배 인장강도</li>
            <li>✓ 최소 2,000시간 작동 수명 피로 시험</li>
            <li>✓ 안전한 고장 모드 (과부하 보호, 비상 하강)</li>
            <li>✓ 환경 성능 (-10°C ~ +40°C)</li>
            <li>✓ 비파괴 검사 방법 개발</li>
        </ul>
        <p><strong>⚠️ 그러나 한국 시장에는 선례가 없어 초기 승인자가 기준을 설정해야 함</strong></p>
    </div>
    """, unsafe_allow_html=True)

elif menu == "📈 시장 진입 전략":
    st.markdown('<p class="main-header">실행 가능한 시장 진입 전략</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">18-30개월 로드맵</p>', unsafe_allow_html=True)
    
    phases = [
        {
            "number": "1",
            "title": "사전 개발 및 규제 탐색",
            "duration": "2-3개월",
            "color": "#3b82f6",
            "tasks": [
                "KOSHA 안전인증부(1544-3089)와 KCESI(02-588-6541) 예비 회의",
                "개념 설계 제시 및 초기 피드백",
                "규제 컨설턴트 참여 (KOSHA/KCESI 절차 전문가)",
                "국제 선례 조사",
                "OEM vs 개조 접근 방식 사업 사례 개발",
                "🔴 중요: 국토교통부에 공식 서면 질의(質疑) 제출"
            ]
        },
        {
            "number": "2",
            "title": "엔지니어링 개발",
            "duration": "6-12개월",
            "color": "#10b981",
            "tasks": [
                "상세한 엔지니어링 설계 완료 (최소 5:1 안전계수)",
                "고장 모드가 치명적 하중 낙하를 초래하지 않도록 설계",
                "동적 하중 조건 처리 확보",
                "벨트 슬립 방지, 장력 유지, 마모 표시기 고려",
                "인증 벨트 구성요소 조달 (Gates, Continental, Optibelt)",
                "프로토타입 시스템 구축 및 시험",
                "내부 안전 분석 (FMEA, FTA) 수행"
            ]
        },
        {
            "number": "3",
            "title": "시험 및 검증",
            "duration": "3-6개월",
            "color": "#f59e0b",
            "tasks": [
                "공인 시험소 참여 (KTC, KOTSA, 국제 공인 시험소)",
                "필수 성능 시험 완료 (하중, 피로, 환경)",
                "한국 표준에 따른 결과 문서화",
                "신뢰성/내구성 연구 수행",
                "국제 표준 (ISO 3691, ASME B30) 참조",
                "최소 요건을 초과하는 포괄적 시험 권장"
            ]
        },
        {
            "number": "4",
            "title": "인증 신청",
            "duration": "3-6개월",
            "color": "#8b5cf6",
            "tasks": [
                "완전한 문서 패키지 준비",
                "적절한 기관에 제출 (KOTSA/KCESI 또는 지방 당국)",
                "추가 정보 요청에 신속 대응",
                "공장 심사 (OEM의 경우) 받기",
                "승인/인증 수령",
                "⚠️ 당국이 신규 변경에 신중할 수 있으므로 추가 시간 예상"
            ]
        },
        {
            "number": "5",
            "title": "시장 출시",
            "duration": "지속적",
            "color": "#ef4444",
            "tasks": [
                "승인된 설계 등록",
                "서비스/지원 네트워크 구축",
                "설치자/사용자 교육 프로그램 개발",
                "품질 관리 및 모니터링 시스템 구현",
                "장기 부품 가용성 확보",
                "유지보수 및 검사 프로토콜 수립"
            ]
        }
    ]
    
    for phase in phases:
        with st.expander(f"**Phase {phase['number']}: {phase['title']}** `{phase['duration']}`", expanded=False):
            for task in phase['tasks']:
                if '🔴' in task or '⚠️' in task:
                    st.markdown(f"**{task}**")
                else:
                    st.markdown(f"• {task}")
    
    st.markdown("---")
    
    st.info("**총 예상 시간표:** 개념에서 시장까지 **18-30개월**")
    
    # 타임라인 시각화
    st.markdown("### 📊 단계별 타임라인")
    
    timeline_data = {
        "Phase": ["1단계", "2단계", "3단계", "4단계", "5단계"],
        "Start": [0, 3, 15, 21, 27],
        "Duration": [3, 12, 6, 6, 3],
        "Task": [
            "사전 개발 및 규제 탐색",
            "엔지니어링 개발",
            "시험 및 검증",
            "인증 신청",
            "시장 출시"
        ]
    }
    
    fig = go.Figure()
    
    colors = ['#3b82f6', '#10b981', '#f59e0b', '#8b5cf6', '#ef4444']
    
    for i, (phase, start, duration, task) in enumerate(zip(
        timeline_data["Phase"],
        timeline_data["Start"],
        timeline_data["Duration"],
        timeline_data["Task"]
    )):
        fig.add_trace(go.Bar(
            x=[duration],
            y=[phase],
            orientation='h',
            name=task,
            marker=dict(color=colors[i]),
            text=f"{task} ({duration}개월)",
            textposition='inside',
            base=start
        ))
    
    fig.update_layout(
        title="단계별 진행 타임라인",
        xaxis_title="개월",
        yaxis_title="단계",
        barmode='stack',
        showlegend=False,
        height=400
    )
    
    st.plotly_chart(fig, use_container_width=True)

elif menu == "💰 비용 계산기":
    st.markdown('<p class="main-header">비용 계산기</p>', unsafe_allow_html=True)
    
    st.markdown("### 프로젝트 설정")
    
    col1, col2 = st.columns(2)
    
    with col1:
        approach = st.radio(
            "접근 방식 선택",
            ["OEM 공급", "사후 개조"],
            help="OEM: 신제품 개발 및 형식승인 / 사후 개조: 기존 장비 개조 프로그램"
        )
    
    with col2:
        if approach == "사후 개조":
            units = st.number_input("개조할 장비 수량", min_value=1, value=10, step=1)
        else:
            units = 0
    
    st.markdown("---")
    
    st.markdown("### 💰 예상 비용 분석")
    
    if approach == "OEM 공급":
        st.markdown("#### 초기 투자")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("엔지니어링 및 설계", "5천만-1억원")
        with col2:
            st.metric("프로토타입 개발", "3천만-8천만원")
        with col3:
            st.metric("시험 및 인증", "1천만-3.5천만원")
        
        st.markdown("---")
        
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown("#### 초기 투자 총계")
        with col2:
            st.markdown("#### **1억-2.5억원**")
        
        st.markdown("---")
        
        st.markdown("#### 연간 지속 비용")
        
        annual_costs = {
            "항목": ["확인 심사", "품질 모니터링", "교육 및 지원"],
            "비용": ["200-500만원", "500-1,000만원", "300-800만원"]
        }
        df_annual = pd.DataFrame(annual_costs)
        st.table(df_annual)
        
        # 비용 차트
        st.markdown("#### 📊 비용 구성")
        
        fig = go.Figure(data=[
            go.Bar(
                name='최소',
                x=['엔지니어링', '프로토타입', '시험 및 인증'],
                y=[50, 30, 10],
                marker_color='#3b82f6'
            ),
            go.Bar(
                name='최대',
                x=['엔지니어링', '프로토타입', '시험 및 인증'],
                y=[100, 80, 35],
                marker_color='#93c5fd'
            )
        ])
        
        fig.update_layout(
            title='초기 투자 비용 (백만원)',
            barmode='group',
            yaxis_title='백만원',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    else:  # 사후 개조
        st.markdown("#### 초기 투자")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("엔지니어링 및 설계", "2천만-5천만원")
        with col2:
            st.metric("프로토타입 및 시험", "2천만-4천만원")
        with col3:
            st.metric("승인 절차", "500-1,000만원")
        
        st.markdown("---")
        
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown("#### 프로그램 개발 총비용")
        with col2:
            st.markdown("#### **5천만-1억원**")
        
        st.markdown("---")
        
        st.markdown("#### 장비당 비용")
        
        per_unit_min = 1.0  # 백만원
        per_unit_max = 3.0  # 백만원
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("장비 1대당", f"{per_unit_min}-{per_unit_max}백만원")
        with col2:
            total_unit_cost = units * ((per_unit_min + per_unit_max) / 2)
            st.metric(f"{units}대 총 장비당 비용", f"{total_unit_cost:.1f}백만원")
        
        st.markdown("---")
        
        program_dev_avg = 75  # 백만원
        total_cost = program_dev_avg + total_unit_cost
        
        st.success(f"""
        ### 프로그램 총 비용
        # {total_cost:.1f}백만원
        
        프로그램 개발: {program_dev_avg}백만원 + 장비당 비용: {total_unit_cost:.1f}백만원
        """)
        
        # 장비 수량별 비용 차트
        st.markdown("#### 📊 장비 수량별 총 비용")
        
        unit_range = range(1, min(units * 2 + 1, 51))
        costs = [program_dev_avg + u * ((per_unit_min + per_unit_max) / 2) for u in unit_range]
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=list(unit_range),
            y=costs,
            mode='lines+markers',
            name='총 비용',
            line=dict(color='#3b82f6', width=3),
            marker=dict(size=6)
        ))
        
        # 현재 선택한 수량 강조
        fig.add_trace(go.Scatter(
            x=[units],
            y=[total_cost],
            mode='markers',
            name='선택한 수량',
            marker=dict(size=12, color='#ef4444')
        ))
        
        fig.update_layout(
            title='장비 수량별 총 비용',
            xaxis_title='장비 수량 (대)',
            yaxis_title='총 비용 (백만원)',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    st.warning("""
    ⚠️ **비용-편익 현실 점검**
    
    이러한 이익은 **대규모 배포에서만 규제 승인 비용을 정당화**합니다:
    - 유지보수 감소 (체인 윤활 불필요)
    - 다운타임 감소 (체인 마모가 더 빠름)
    - 소음 및 진동 감소
    - 에너지 효율 증가 (무게 감소)
    - 위치 정확도 향상 (자동화 응용)
    
    ⚠️ **소규모 시장이나 제한된 응용 분야의 경우 투자 회수가 어려울 수 있습니다.**
    """)

elif menu == "📝 실행 체크리스트":
    st.markdown('<p class="main-header">실행 체크리스트</p>', unsafe_allow_html=True)
    
    st.info("시장 진입을 위한 포괄적인 실행 체크리스트입니다. 각 항목을 완료하면서 진행 상황을 추적하세요.")
    
    checklists = {
        "🔴 즉시 조치 사항": [
            ("im1", "KOSHA 안전인증부(1544-3089) 연락 및 예비 회의 일정", True),
            ("im2", "KCESI 형식승인부(02-588-6541) 연락 및 예비 회의 일정", True),
            ("im3", "국토교통부에 공식 서면 질의(質疑) 제출", True),
            ("im4", "전문 규제 컨설턴트 물색 및 참여", False),
            ("im5", "국제 선례 및 승인 사례 조사", False)
        ],
        "📋 규제 준비": [
            ("reg1", "개념 설계 문서 준비", False),
            ("reg2", "OEM vs 개조 접근 방식 결정", False),
            ("reg3", "규제 당국으로부터 서면 지침 확보", False),
            ("reg4", "등록된 기술사(技術士) 참여", False),
            ("reg5", "잠재적 OEM 파트너 식별 및 협의", False)
        ],
        "🔬 기술 개발": [
            ("tech1", "상세 엔지니어링 설계 (5:1 안전계수)", False),
            ("tech2", "인증 벨트 구성요소 조달 (Gates, Continental, Optibelt)", False),
            ("tech3", "프로토타입 시스템 구축", False),
            ("tech4", "내부 안전 분석 (FMEA, FTA) 수행", False),
            ("tech5", "고장 모드 및 안전 메커니즘 설계", False),
            ("tech6", "비파괴 검사 방법 개발", False)
        ],
        "🧪 시험 및 검증": [
            ("test1", "공인 시험소 선정 및 계약 (KTC, KOTSA)", False),
            ("test2", "정격 용량의 2배 하중시험 완료", False),
            ("test3", "최소 2,000시간 피로시험 완료", False),
            ("test4", "동적 하중시험 수행", False),
            ("test5", "환경시험 (-10°C ~ +40°C, 습도, 먼지)", False),
            ("test6", "시험 결과 한국 표준에 따라 문서화", False)
        ],
        "✅ 승인 신청": [
            ("app1", "형식승인 신청서 (건설기계관리법 시행규칙 별지 제26호)", False),
            ("app2", "건설기계제원표 작성", False),
            ("app3", "벨트 구동 시스템 상세 도면", False),
            ("app4", "하중 용량 계산 및 안전계수 분석", False),
            ("app5", "재료 인증서 확보", False),
            ("app6", "제조 시설 증명", False),
            ("app7", "완전한 문서 패키지 제출", False)
        ],
        "⚠️ 리스크 관리": [
            ("risk1", "제품 책임 보험 확보", True),
            ("risk2", "보험사에 변경 사항 공개", False),
            ("risk3", "중대재해처벌법 대응 안전 프로토콜 구현", False),
            ("risk4", "모든 결정과 승인 문서화 체계 구축", False),
            ("risk5", "사고 대응 절차 수립", False),
            ("risk6", "법률 자문 확보", False)
        ]
    }
    
    # 전체 진행률 계산
    total_items = sum(len(items) for items in checklists.values())
    completed_items = sum(1 for items in checklists.values() for item_id, text, is_critical in items if st.session_state.checklist.get(item_id, False))
    overall_progress = (completed_items / total_items) * 100 if total_items > 0 else 0
    
    st.markdown(f"### 전체 진행률: {completed_items}/{total_items} ({overall_progress:.1f}%)")
    st.progress(overall_progress / 100)
    
    st.markdown("---")
    
    for category, items in checklists.items():
        with st.expander(category, expanded=True):
            category_completed = sum(1 for item_id, _, _ in items if st.session_state.checklist.get(item_id, False))
            category_total = len(items)
            category_progress = (category_completed / category_total) * 100 if category_total > 0 else 0
            
            st.caption(f"완료: {category_completed}/{category_total} ({category_progress:.0f}%)")
            st.progress(category_progress / 100)
            
            for item_id, text, is_critical in items:
                col1, col2 = st.columns([0.1, 0.9])
                with col1:
                    checked = st.checkbox("", key=item_id, value=st.session_state.checklist.get(item_id, False))
                    st.session_state.checklist[item_id] = checked
                with col2:
                    if is_critical:
                        st.markdown(f"**{text}** 🔴")
                    else:
                        if checked:
                            st.markdown(f"~~{text}~~")
                        else:
                            st.markdown(text)
    
    st.markdown("---")
    
    st.error("""
    ### ⚠️ 중요 경고
    
    **사전 규제 명확화 없이는 절대 진행하지 마십시오**
    
    서면 지침을 확보하고 승인 경로를 확립한 후에만 상당한 엔지니어링 및 시험 투자를 진행하십시오. 
    보수적 접근과 규제 당국과의 긴밀한 협력이 성공 가능성을 극대화합니다.
    """)

# Footer
st.markdown("---")
st.caption("© 2025 지게차 체인→벨트 변경 가이드 | 최종 업데이트: 2025년 11월")
