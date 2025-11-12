import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# 페이지 설정
st.set_page_config(page_title="리프트 벨트 전환 분석 대시보드", layout="wide")

# 데이터 준비 (보고서 내용 기반)
feasibility_data = pd.DataFrame({
    "장비 유형": ["산업용 화물 리프트", "무인 운반차 (AGV)", "유인 지게차", "승객용 엘리베이터"],
    "실현 가능성 점수": [90, 75, 40, 5],
    "안전율 요구": ["5:1", "5:1", "5:1", "12:1 ~ 16:1"],
    "주요 장벽": ["없음 (규정 준수 시)", "모니터링 시스템 필요", "면허 및 충격하중", "법적 불가능 (형식승인 불가)"],
    "시장 진입 추천": ["단기 (즉시 가능)", "단기/중기", "중기", "진입 금지"]
})

certification_steps = {
    "서면심사": [15, 30], # 최소일, 최대일
    "공장심사": [20, 45],
    "제품심사": [15, 60],
    "보완/재시험": [30, 60]
}

# 사이드바
st.sidebar.title("⚙️ 설정 및 필터")
st.sidebar.info("한국 리프트 체인의 타이밍벨트 전환: 법규 및 인증 종합 분석 보고서 기반")
selected_equipment = st.sidebar.selectbox(
    "분석할 장비 유형을 선택하세요:",
    feasibility_data["장비 유형"].unique()
)

# 타이틀
st.title("🏗️ 리프트 체인 → 타이밍벨트 전환 분석 대시보드")
st.markdown("---")

# 탭 구성
tab1, tab2, tab3, tab4 = st.tabs(["📊 종합 현황", "💰 인증 시뮬레이터", "⚖️ 법규 상세", "🚀 전략 로드맵"])

# --- TAB 1: 종합 현황 ---
with tab1:
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("장비별 실현 가능성 비교")
        fig = px.bar(
            feasibility_data, 
            x="장비 유형", 
            y="실현 가능성 점수", 
            color="실현 가능성 점수",
            color_continuous_scale="RdYlGn",
            text="시장 진입 추천",
            title="규제 및 기술적 장벽을 고려한 실현 가능성 (100점 만점)"
        )
        st.plotly_chart(fig, use_container_width=True)
        
    with col2:
        st.subheader("📌 핵심 인사이트")
        target_info = feasibility_data[feasibility_data["장비 유형"] == selected_equipment].iloc[0]
        
        st.metric(label="안전율 요구사항", value=target_info["안전율 요구"])
        
        if target_info["실현 가능성 점수"] > 80:
            st.success(f"판단: {target_info['시장 진입 추천']}")
        elif target_info["실현 가능성 점수"] > 50:
            st.warning(f"판단: {target_info['시장 진입 추천']}")
        else:
            st.error(f"판단: {target_info['시장 진입 추천']}")
            
        st.markdown(f"**주요 장벽:**\n\n{target_info['주요 장벽']}")

# --- TAB 2: 인증 시뮬레이터 ---
with tab2:
    st.subheader("🛠️ 인증 비용 및 기간 예측 시뮬레이터")
    st.markdown("> **Note:** '주요구조부 변경'에 해당하여 전면 재인증이 필요한 시나리오입니다.")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### 예상 비용 산출")
        base_cost = st.slider("기본 심사 비용 범위 (만원)", 500, 1500, (500, 1000))
        consulting = st.checkbox("외부 컨설팅 포함 (+200만원)")
        overseas = st.checkbox("해외 제조사/공장 심사 (+300만원)")
        
        total_min = base_cost[0] + (200 if consulting else 0) + (300 if overseas else 0)
        total_max = base_cost[1] + (200 if consulting else 0) + (300 if overseas else 0)
        
        st.metric(label="예상 총 비용", value=f"{total_min} ~ {total_max} 만원")
        
    with col2:
        st.markdown("#### 예상 소요 기간")
        risk_factor = st.radio("시험 난이도 (보완 확률)", ["보통 (표준)", "어려움 (재시험 가능성)"])
        
        min_days = sum([v[0] for k, v in certification_steps.items() if k != "보완/재시험"])
        max_days = sum([v[1] for k, v in certification_steps.items() if k != "보완/재시험"])
        
        if risk_factor == "어려움 (재시험 가능성)":
            min_days += certification_steps["보완/재시험"][0]
            max_days += certification_steps["보완/재시험"][1]
            
        st.metric(label="예상 소요 기간", value=f"{min_days/30:.1f} ~ {max_days/30:.1f} 개월")

    # 타임라인 차트
    st.markdown("#### 📅 인증 프로세스 타임라인")
    df_timeline = pd.DataFrame([
        dict(Task="서면심사", Start='2024-01-01', Finish='2024-01-30', Phase='행정'),
        dict(Task="공장심사", Start='2024-02-01', Finish='2024-03-15', Phase='현장'),
        dict(Task="제품심사(성능시험)", Start='2024-03-16', Finish='2024-05-15', Phase='시험'),
    ])
    fig_timeline = px.timeline(df_timeline, x_start="Start", x_end="Finish", y="Task", color="Phase")
    st.plotly_chart(fig_timeline, use_container_width=True)

# --- TAB 3: 법규 상세 ---
with tab3:
    st.subheader("⚖️ 관련 법규 및 규제 상세 분석")
    
    st.markdown("""
    | 구분 | 내용 | 위험도 |
    |---|---|---|
    | **주요구조부 변경** | 체인 → 벨트 변경은 단순 수리가 아닌 '주요구조부 변경'으로 간주됨 | 🔴 높음 |
    | **승객용 엘리베이터** | 승강기안전관리법상 와이어로프/체인만 허용. **타이밍벨트 명백한 불법.** | 🔴 치명적 |
    | **산업용 리프트** | 0.5톤 미만도 2024년부터 안전인증 대상. 단, 안전율 5:1로 진입 가능. | 🟡 중간 |
    | **AGV 규제** | ISO 3691-4 적용. 벨트 금지 조항 없음. 설계 유연성 높음. | 🟢 낮음 |
    """)
    
    st.warning("⚠️ **경고:** 승객용 엘리베이터에 인증 없는 벨트 개조 시 최대 5년 징역 또는 5,000만원 벌금이 부과됩니다.")
    
    st.markdown("### 🌍 글로벌 벤치마킹 (Fact Check)")
    col1, col2 = st.columns(2)
    with col1:
        st.info("**Otis Gen2 / KONE UltraRope**")
        st.write("- 성공 사례이나, 이는 **특수 평벨트(Flat Belt)**임")
        st.write("- 동력전달용 **타이밍벨트(Toothed Belt)**가 아님")
        st.write("- 국제 표준(ASME/EN) 인증 완료 제품")
    with col2:
        st.error("**일반 타이밍벨트 적용**")
        st.write("- 리프팅 용도로는 국제적으로도 승인 사례 드뭄")
        st.write("- 주로 창고 랙 피더 등 자재 운반용으로 제한")

# --- TAB 4: 전략 로드맵 ---
with tab4:
    st.subheader("🚀 시장 진입 실행 전략 로드맵")
    
    roadmap_data = {
        "단계": ["단기 (1-2년)", "단기 (1-2년)", "중기 (3-5년)", "중기 (3-5년)", "장기 (5년+)"],
        "목표": ["저용량 화물 리프트 공략", "AGV 신규 설계 적용", "국제 인증(CE/ASME) 획득", "KOSHA 벨트 안전기준 수립", "승객용 시장 검토"],
        "세부사항": ["0.5톤 미만, 3중 안전장치", "모니터링 시스템 결합", "해외 레퍼런스 확보", "규제 샌드박스/협의", "법적 제한 해소 후"]
    }
    st.table(pd.DataFrame(roadmap_data))
    
    st.markdown("### ✅ 제조사 필수 액션 아이템")
    st.markdown("""
    1. **규제 분류 확정:** KOSHA 사전 상담을 통해 적용 프레임워크 확인
    2. **안전율 확보:** 최소 6:1 이상 설계 권장 (법적 기준 5:1 상회)
    3. **시험 데이터:** 인장강도 외 피로도, 화학 저항성 등 KCs 요구 항목 사전 테스트
    4. **문서화:** 위험성 평가서 및 한국어 매뉴얼 작성 필수
    """)