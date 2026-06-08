mport
streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Matplotlib 한글 폰트 설정 (시스템 환경 호환)
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

# 실내디자인과 감성의 파스텔톤 컬러 팔레트 정의
PASTEL_BLUE = '#AEC6CF'  # 긍정/선호 지수용 소프트 블루
PASTEL_PINK = '#FFB7B2'  # 부정/불편 지수용 뮤티드 핑크
PASTEL_PURPLE = '#E8AEFF'  # 혼합/포인트용 라벤더
PASTEL_GREEN = '#BFFCC6'  # 플랜테리어/자연주의용 민트그린
TEXT_COLOR = '#4A4A4A'  # 차트 내 가독성을 위한 다크 그레이


# 1. 연구 목적에 맞춤화된 데이터셋 생성 함수
def load_trend_data():
    """
    오늘의집 원룸/오피스텔 필터링 데이터 소스에서 추출된
    공간별 감성 지향점과 현실적 페인 포인트를 매칭한 고도화된 가상 데이터를 생성합니다.
    """
    # 데이터 소스 1: 온라인 집들이 피드 (시각적, 감성적 인테리어 지향점)
    source_1 = pd.DataFrame({
        '공간': ['침실', '침실', '거실', '거실', '주방', '주방'],
        '디자인_키워드': ['웜앤코지(휴식)', '미니멀리즘(비움)', '플랜테리어(자연)', '레이어드(멀티)', '화이트&우드(깔끔)', '카페장(감성)'],
        '선호_지수': [88, 75, 82, 94, 70, 79],
        '추천_가구_소품': ['저상형 가죽 침대, 패브릭 무드등', '벽면 일체형 무지주 선반, 서랍형 침대', '플랜트 스탠드, 원목 모듈 선반', '폴딩 가변형 테이블, 이동식 파티션',
                     '미니 아일랜드 식탁, 매립형 슬림 선반', '우드 홈바 수납장, 유리 와인잔 랙']
    })

    # 데이터 소스 2: 온라인 집사진 카드 컬렉션 (현실적 공간 불만 및 질문)
    source_2 = pd.DataFrame({
        '공간': ['침실', '침실', '거실', '거실', '주방', '주방'],
        '불편_키워드': ['수납 부족', '패브릭 먼지/관리', '배선 복잡/콘센트', '좁은 거실 동선', '조리대 공간 협소', '환기/음식 냄새'],
        '불편_지수': [92, 68, 85, 74, 89, 81]
    })

    # 두 소스의 공간 특성을 물리적으로 결합
    combined_df = pd.merge(source_1, source_2, on='공간')
    return combined_df


# 2. 핵심 선호 가치 및 키워드 분석 카드
def display_core_values():
    """
    1인 가구가 가장 선호하는 4대 주거 공간적 가치와 핵심 가구/소품 매칭 구조를 표출합니다.
    """
    st.markdown("## 1. [핵심가치 분석] 1인 가구 인테리어 스타일링 선호 가치")
    st.markdown("<p style='color:#7F8C8D; font-size:14px;'>최근 1인 가구 소비자 커뮤니티 데이터에서 도출된 가장 지향적인 4가지 공간 컨셉입니다.</p>",
                unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div style='background-color: #F0F4F8; padding: 18px; border-radius: 10px; margin-bottom: 15px; border-left: 5px solid {PASTEL_BLUE};'>
            <h4 style='color:#2C3E50; margin-top:0;'>🌿 플랜테리어 & 내추럴이즘 (Planterior)</h4>
            <p style='font-size: 13px; color:{TEXT_COLOR};'>공간의 협소함을 자연물로 치유하고자 하는 가치로, 심리적 안정과 공기 정화를 동시에 추구합니다.</p>
            <span style='font-size: 12px; font-weight:bold; color:#2980B9;'>핵심 소품:</span> <span style='font-size:12px;'>플랜트 스탠드, 행잉 플랜트, 토분, 린넨 커튼</span>
        </div>
        <div style='background-color: #FFF0F2; padding: 18px; border-radius: 10px; margin-bottom: 15px; border-left: 5px solid {PASTEL_PINK};'>
            <h4 style='color:#2C3E50; margin-top:0;'>🧘 미니멀리즘 & 시각적 비움 (Minimalism)</h4>
            <p style='font-size: 13px; color:{TEXT_COLOR};'>불필요한 시각적 자극을 줄여 공간을 더 넓어 보이게 하고, 소유보다 여백의 미를 강조합니다.</p>
            <span style='font-size: 12px; font-weight:bold; color:#C0392B;'>핵심 소품:</span> <span style='font-size:12px;'>빌트인 수납장, 무지주 벽선반, 모듈형 플랫 가구</span>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div style='background-color: #F9F0FF; padding: 18px; border-radius: 10px; margin-bottom: 15px; border-left: 5px solid {PASTEL_PURPLE};'>
            <h4 style='color:#2C3E50; margin-top:0;'>☕ 웜앤코지 홈카페 (Warm & Cozy)</h4>
            <p style='font-size: 13px; color:{TEXT_COLOR};'>외부의 상업적인 카페 대신 집을 나만의 온전한 휴식 공간이자 감성 공간으로 꾸미는 경향입니다.</p>
            <span style='font-size: 12px; font-weight:bold; color:#8E44AD;'>핵심 소품:</span> <span style='font-size:12px;'>단스탠드 조명, 우드 홈바 테이블, 패브릭 포스터</span>
        </div>
        <div style='background-color: #E8F8F5; padding: 18px; border-radius: 10px; margin-bottom: 15px; border-left: 5px solid {PASTEL_GREEN};'>
            <h4 style='color:#27AE60; margin-top:0;'>🧩 레이어드 스페이스 (Layered Space)</h4>
            <p style='font-size: 13px; color:{TEXT_COLOR};'>재택근무, 취미, 수면 등 하나의 방에 가변적 레이아웃을 도입해 공간 효율성을 다각화합니다.</p>
            <span style='font-size: 12px; font-weight:bold; color:#27AE60;'>핵심 소품:</span> <span style='font-size:12px;'>바퀴 달린 트롤리, 폴딩 스크린, 가동식 소파베드</span>
        </div>
        """, unsafe_allow_html=True)
    st.markdown("---")


# 3. 사이드바 공간 필터링 기능 함수
def filter_data_by_space(df):
    """
    사용자가 원하는 공간을 선택하면 전체 대시보드 구조가 동적으로 동기화되도록 지원합니다.
    """
    st.sidebar.markdown("<h3 style='color:#5D6D7E;'>🏠 공간 선택 필터</h3>", unsafe_allow_html=True)
    space_options = ['전체 보기', '침실', '거실', '주방']
    selected_space = st.sidebar.selectbox("연구 및 분석을 진행할 주거 공간 영역을 지정하세요.", space_options)

    if selected_space == '전체 보기':
        return df, selected_space
    else:
        filtered_df = df[df['공간'] == selected_space]
        return filtered_df, selected_space


# 4. 상호작용형 실시간 데이터 테이블 표출 함수
def display_raw_data(df):
    """
    수집 및 결합 처리가 끝난 라이브 데이터를 스크롤 및 정렬 가능한 형태로 테이블 표출합니다.
    """
    st.markdown("## 2. [데이터 분석] 커뮤니티 데이터 결합(Join) 데이터셋 실시간 조회")
    st.dataframe(df, use_container_width=True)
    st.markdown("---")


# 5. 파스텔톤 맞춤형 차트 및 교차 상관관계 시각화 (대각선 배치 집중 보완)
def display_plots(df, selected_space):
    """
    선호도와 현실적 불편 지수를 파스텔톤 차트로 교차 시각화합니다.
    교차 분석 그래프의 텍스트 레이블을 대각선 방향으로 배열하여 가독성을 높였습니다.
    """
    st.markdown(f"## 3. [시각화 프로파일] {selected_space}의 이상적 지향점 vs 현실적 페인 포인트 간극")

    if df.empty:
        st.warning("분석할 데이터가 존재하지 않습니다.")
        return

    col1, col2 = st.columns(2)

    # 5-1. 디자인 키워드 막대그래프
    with col1:
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.bar(df['디자인_키워드'], df['선호_지수'], color=PASTEL_BLUE, edgecolor='#BDC3C7', width=0.4)
        ax.set_title("오늘의집 디자인 키워드별 선호 지수 (이상)", fontsize=11, color=TEXT_COLOR, pad=10)
        ax.set_ylabel("긍정 선호도 (점)", fontsize=9, color=TEXT_COLOR)
        ax.tick_params(axis='x', labelsize=8, rotation=45)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        fig.tight_layout()
        st.pyplot(fig)

    # 5-2. 현실적 불편 지수 막대그래프
    with col2:
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.bar(df['불편_키워드'], df['불편_지수'], color=PASTEL_PINK, edgecolor='#BDC3C7', width=0.4)
        ax.set_title("현실적 공간 불만 및 페인 포인트 지수 (현실)", fontsize=11, color=TEXT_COLOR, pad=10)
        ax.set_ylabel("부정 불편도 (점)", fontsize=9, color=TEXT_COLOR)
        ax.tick_params(axis='x', labelsize=8, rotation=45)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        fig.tight_layout()
        st.pyplot(fig)

    # 5-3. 교차 프로파일 꺾은선 그래프 (대각선 정렬 최적화)
    st.markdown("### 공간 컨셉별 '디자인 선호도'와 '현실적 불편도' 교차 프로파일 분석")
    fig, ax1 = plt.subplots(figsize=(11, 4.8))

    x_labels = df['공간'] + " (" + df['디자인_키워드'] + " / " + df['불편_키워드'] + ")"

    # 디자인 선호도 축 (좌측 - 블루 라인)
    ax1.plot(x_labels, df['선호_지수'], marker='o', color='#5D9CEC', label='디자인 선호도 (이상)', linewidth=2.5, markersize=6)
    ax1.set_ylabel("디자인 선호 지수", color='#5D9CEC', fontsize=10, fontweight='bold')
    ax1.tick_params(axis='y', labelcolor='#5D9CEC', labelsize=9)

    # [핵심 수정 개정안]: 글자들을 대각선(45도) 방향으로 자연스럽게 흐르도록 배치하고, 글자 끝이 눈금에 정확히 닿도록 우측 정렬 지정
    ax1.set_xticklabels(x_labels, rotation=45, ha='right', rotation_mode='anchor', fontsize=8.5, color=TEXT_COLOR)
    ax1.spines['top'].set_visible(False)

    # 현실적 불편도 축 (우측 쌍축 - 오렌지 핑크 라인)
    ax2 = ax1.twinx()
    ax2.plot(x_labels, df['불편_지수'], marker='s', color='#FC6E51', label='현실적 불편도 (현실)', linewidth=2.5, markersize=6,
             linestyle='--')
    ax2.set_ylabel("현실적 불편 지수", color='#FC6E51', fontsize=10, fontweight='bold')
    ax2.tick_params(axis='y', labelcolor='#FC6E51', labelsize=9)
    ax2.spines['top'].set_visible(False)

    plt.title("공간별 이상(감성 지향)과 현실(물리적 한계)의 교차 분석 간극 프로파일", fontsize=12, pad=15, color=TEXT_COLOR)

    # 대각선 텍스트가 플랫 차트의 외곽 프레임 아래로 잘리지 않도록 동적 안전 하단 여백 설정
    fig.subplots_adjust(bottom=0.25)

    st.pyplot(fig)
    st.markdown("---")


# 6. 실내디자인학 가이드라인 함수
def display_design_insights(selected_space):
    """
    공간별 공통점(수납 압박, 다기능 요구)과 차이점을 실내디자인 관점에서 심층 학술 분석 패널로 자동 표출합니다.
    """
    st.markdown("## 4. [공간 솔루션] 실내디자인학적 전공 특화 공간 솔루션 가이드라인")

    if selected_space == '전체 보기':
        insight_html = """
        오늘의집 피드를 종합 분석한 결과, 1인 가구 주거 공간의 공통된 본질적 문제는 <b><span style='color:red;'>면적의 협소성</span></b>과 이로 인한 <b><span style='color:red;'>수납의 한계</span></b>입니다. 
        반면, 공간별 차이점은 침실에서는 정서적 안정을 위한 '감성 가구' 중심의 지향점을 보이고, 거실과 주방에서는 워크인 동선 확보와 기능성 하드웨어 같은 '물리적 솔루션'을 원한다는 점입니다. 
        이를 관통하는 통합 가이드라인은 공간의 가변성을 부여하는 <b><span style='color:red;'>멀티포지셔닝 가구 레이아웃</span></b>을 설계하는 것입니다. 
        시각적 복잡도를 완전히 낮추기 위해 실내 구조물의 마감재 색채 계획은 명도가 높은 <b><span style='color:red;'>파스텔 모노톤</span></b>을 주조색으로 설정하고, 시선이 머무는 초점(Focus Column)에 한해 가구 디자인 포인트 요소를 부여하는 <b><span style='color:red;'>시각적 구획(Visual Zoning)</span></b> 법칙을 제안합니다.
        """
    elif selected_space == '침실':
        insight_html = """
        침실 영역의 이상적 지향점은 웜앤코지 스타일의 감성 충족이지만, 현실은 <b><span style='color:red;'>패브릭 관리난</span></b>과 거대한 부피의 침대가 유발하는 <b><span style='color:red;'>수납 구조 붕괴</span></b>입니다. 
        실내디자인적 해결책은 가구의 높이를 전반적으로 낮추어 빈 상부 체적 공간을 넓히는 <b><span style='color:red;'>저상형 배치 솔루션</span></b>입니다. 
        침대 하단 전면을 슬라이딩 서랍으로 구성하는 <b><span style='color:red;'>수납형 하부 프레임</span></b>을 의무 도입하고, 벽면에는 벽지와 톤을 맞춘 <b><span style='color:red;'>무지주 선반 시스템</span></b>을 도입해 바닥면 점유율(Floor Area Ratio)을 줄여야 합니다. 
        섬유 먼지 유발 문제를 예방하기 위해 침구 주변 가구 마감재는 정전기 방지 가공 처리가 된 소재를 선정하며, 수면 및 휴식의 밀도를 높이기 위해 조도가 부드럽게 분산되는 비직접식 <b><span style='color:red;'>건축화 간접 조명</span></b> 레이어 설계를 적극 반영해야 합니다.
        """
    elif selected_space == '거실':
        insight_html = """
        원룸 오피스텔 거실은 홈카페나 식음, 재택 근무가 복합화된 레이어드 스페이스를 추구하나, 현실적으로는 기기 확장에 따른 <b><span style='color:red;'>배선 복잡</span></b>과 동선 방해가 페인 포인트로 꼽힙니다. 
        공간 디자이너는 이를 해결하기 위해 물리적인 가구 대신 이동식 월(Wall)이나 <b><span style='color:red;'>가동식 파티션 선반</span></b>을 배치하여 개방감을 해치지 않으면서 영역을 쪼개는 구조를 설계해야 합니다. 
        각종 가전기기의 전선 엉킴을 미연에 방지하기 위하여 배선 통로가 매립된 <b><span style='color:red;'>배선 통합형 모듈 가구</span></b>나 인클로저 수납장을 스펙에 반영하는 것이 필수적입니다. 
        가변적 동선 마진을 최소 600mm 이상 확보할 수 있도록 평상시에는 콤팩트하게 축소되는 <b><span style='color:red;'>익스텐션 폴딩 가구</span></b>를 가구 배치 중심 축으로 삼을 것을 조언합니다.
        """
    elif selected_space == '주방':
        insight_html = """
        1인 가구 주방은 소형 미니멀 가전 위주의 화사한 스타일링을 선호하나, 실질적으로는 <b><span style='color:red;'>조리대 협소</span></b>로 인한 조리 기능 마비와 <b><span style='color:red;'>환기 시스템 불량</span></b>이 지속적인 부정 지수를 형성합니다. 
        디자인적 마스터플랜으로는 싱크대 상판의 연장선 역할을 담당할 수 있도록 높이가 정밀하게 정렬된 <b><span style='color:red;'>다기능 이동식 트롤리</span></b>를 배정하는 것입니다. 
        싱크대 내부의 수직 공간 밀도를 극대화하는 <b><span style='color:red;'>하부장 슬라이딩 인아웃 랙</span></b>을 적용해 작업대 위에 소품이 적치되지 않도록 완전히 차단해야 합니다. 
        좁은 주방의 시각적 쾌적함을 유지하기 위해 주방 가구 표면은 빛을 반사하는 소재나 밝은 모노톤을 선택하고, 부족한 환기 기능을 보완하기 위해 탄소 필터형 <b><span style='color:red;'>아일랜드 후드</span></b>의 추가 설치나 공기 순환 동선을 고려한 소형 서큘레이터 거치 공간을 의무적으로 반영할 것을 권장합니다.
        """

    st.write(
        f"<div style='background-color: #FDFBF7; padding: 22px; border-radius: 12px; border: 1px solid #F5EFEB; box-shadow: 0 4px 6px rgba(0,0,0,0.02); line-height:1.7;'>{insight_html}</div>",
        unsafe_allow_html=True)


# 7. 프로그램 엔트리 포인트
def main():
    st.set_page_config(layout="wide", page_title="1인 가구 주거 공간 디자인 연구")

    st.markdown("""
        <div style='background-color:#F4F7F6; padding: 25px; border-radius: 15px; margin-bottom:20px; text-align:center;'>
            <h1 style='color:#566573; font-weight: 300; font-family: "Noto Serif KR", sans-serif; margin-bottom:5px;'>1인 가구의 방구석 트렌드</h1>
            <p style='color:#95A5A6; font-size: 15px; margin-top:0;'>인테리어 커뮤니티 키워드 분석을 통한 주거 공간 선호도 및 디자인 프로파일 연구 프로그램</p>
        </div>
    """, unsafe_allow_html=True)

    # 가동 구조 연결
    raw_data = load_trend_data()
    display_core_values()
    filtered_data, selected_space = filter_data_by_space(raw_data)
    display_raw_data(filtered_data)
    display_plots(filtered_data, selected_space)
    display_design_insights(selected_space)


if __name__ == "__main__":
    main()