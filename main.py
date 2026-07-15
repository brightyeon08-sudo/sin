juvenile-crime-dashboard/
│
├── import streamlit as st
import pandas as pd
import plotly.express as px


# 페이지 설정
st.set_page_config(
    page_title="청소년 범죄 분석 대시보드",
    page_icon="🚔",
    layout="wide"
)


# 제목
st.title("🚔 청소년 범죄 데이터 분석 대시보드")
st.write("2015~2024년 범죄유형별 소년 범죄자율 데이터 분석")


# 데이터 불러오기
@st.cache_data
def load_data():
    df = pd.read_csv("data/juvenile_crime.csv")
    return df


try:
    df = load_data()

except:
    st.error("data 폴더 안에 juvenile_crime.csv 파일을 넣어주세요.")
    st.stop()


# 데이터 변환
crime_col = df.columns[0]

long_df = df.melt(
    id_vars=crime_col,
    var_name="연도",
    value_name="범죄자율"
)

long_df.rename(
    columns={crime_col: "범죄유형"},
    inplace=True
)


# KPI
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "분석 기간",
        "2015~2024"
    )

with col2:
    st.metric(
        "범죄 유형",
        len(df)
    )

with col3:
    st.metric(
        "데이터 개수",
        len(long_df)
    )


st.divider()


# 그래프
st.subheader("📈 범죄 유형별 변화")

selected = st.selectbox(
    "범죄 유형 선택",
    long_df["범죄유형"].unique()
)


chart_data = long_df[
    long_df["범죄유형"] == selected
]


fig = px.line(
    chart_data,
    x="연도",
    y="범죄자율",
    markers=True,
    title=f"{selected} 변화 추이"
)


fig.update_layout(
    template="plotly_white",
    title_x=0.5
)


st.plotly_chart(
    fig,
    use_container_width=True
)


# 데이터 보기
st.subheader("📋 데이터 확인")

st.dataframe(
    df,
    use_container_width=True
)


# 다운로드
csv = df.to_csv(index=False).encode("utf-8-sig")

st.download_button(
    "📥 데이터 다운로드",
    csv,
    "juvenile_crime.csv",
    "text/csv"
)
├── streamlit
pandas
numpy
plotly
scikit-learn
├── README.md
│
├── data/
│      juvenile_crime.csv
│
├── pages/
│      1_import streamlit as st
import pandas as pd
import plotly.express as px


st.set_page_config(
    page_title="연도별 추이 분석",
    page_icon="📈",
    layout="wide"
)


st.title("📈 연도별 청소년 범죄 추이 분석")
st.write("범죄유형별 시간에 따른 변화를 확인합니다.")


# 데이터 불러오기
@st.cache_data
def load_data():
    return pd.read_csv("data/juvenile_crime.csv")


try:
    df = load_data()

except:
    st.error("juvenile_crime.csv 파일을 data 폴더에 넣어주세요.")
    st.stop()


# 데이터 형태 변환
crime_col = df.columns[0]

long_df = df.melt(
    id_vars=crime_col,
    var_name="연도",
    value_name="범죄자율"
)


long_df.rename(
    columns={
        crime_col: "범죄유형"
    },
    inplace=True
)


# 범죄 선택
crime = st.selectbox(
    "분석할 범죄유형 선택",
    long_df["범죄유형"].unique()
)


selected_df = long_df[
    long_df["범죄유형"] == crime
]


# 그래프 생성
fig = px.line(
    selected_df,
    x="연도",
    y="범죄자율",
    markers=True,
    title=f"{crime} 연도별 변화"
)


fig.update_layout(
    template="plotly_white",
    title_x=0.5,
    height=550,
    hovermode="x unified"
)


st.plotly_chart(
    fig,
    use_container_width=True
)


# 통계 정보
st.divider()

st.subheader("📊 주요 수치")


col1, col2, col3 = st.columns(3)


with col1:
    st.metric(
        "최고 범죄자율",
        f"{selected_df['범죄자율'].max()}"
    )


with col2:
    st.metric(
        "최저 범죄자율",
        f"{selected_df['범죄자율'].min()}"
    )


with col3:
    st.metric(
        "평균 범죄자율",
        f"{round(selected_df['범죄자율'].mean(),1)}"
    )


# 데이터 표
st.subheader("📋 상세 데이터")

st.dataframe(
    selected_df,
    use_container_width=True
)
│      2_import streamlit as st
import pandas as pd
import plotly.express as px


st.set_page_config(
    page_title="범죄유형 분석",
    page_icon="📊",
    layout="wide"
)


st.title("📊 청소년 범죄 유형 분석")
st.write("범죄유형별 규모와 비중을 비교합니다.")


# 데이터 불러오기
@st.cache_data
def load_data():
    return pd.read_csv("data/juvenile_crime.csv")


try:
    df = load_data()

except:
    st.error("juvenile_crime.csv 파일을 data 폴더에 넣어주세요.")
    st.stop()


crime_col = df.columns[0]


# 최신 연도 선택
years = df.columns[1:]

selected_year = st.selectbox(
    "분석할 연도 선택",
    years,
    index=len(years)-1
)


# 최신 연도 데이터
analysis_df = df[[crime_col, selected_year]].copy()

analysis_df.columns = [
    "범죄유형",
    "범죄자율"
]


# 숫자 변환
analysis_df["범죄자율"] = pd.to_numeric(
    analysis_df["범죄자율"],
    errors="coerce"
)


analysis_df = analysis_df.dropna()


# 막대그래프
st.subheader("📈 범죄유형별 비교")


fig = px.bar(
    analysis_df,
    x="범죄유형",
    y="범죄자율",
    text="범죄자율",
    title=f"{selected_year}년 범죄유형별 범죄자율",
    template="plotly_white"
)


fig.update_layout(
    title_x=0.5,
    height=600,
    xaxis_tickangle=-45
)


st.plotly_chart(
    fig,
    use_container_width=True
)


# 비율 분석
st.subheader("🥧 범죄 비중")


pie_fig = px.pie(
    analysis_df,
    names="범죄유형",
    values="범죄자율",
    title=f"{selected_year}년 범죄유형별 비율",
    template="plotly_white"
)


pie_fig.update_layout(
    title_x=0.5
)


st.plotly_chart(
    pie_fig,
    use_container_width=True
)


# 데이터 표
st.subheader("📋 데이터 확인")

st.dataframe(
    analysis_df,
    use_container_width=True
)
│      3import streamlit as st
import pandas as pd
import plotly.express as px


st.set_page_config(
    page_title="증감률 분석",
    page_icon="📉",
    layout="wide"
)


st.title("📉 청소년 범죄 증감률 분석")
st.write("기간별 범죄 변화 정도를 분석합니다.")


# 데이터 불러오기
@st.cache_data
def load_data():
    return pd.read_csv("data/juvenile_crime.csv")


try:
    df = load_data()

except:
    st.error("juvenile_crime.csv 파일을 data 폴더에 넣어주세요.")
    st.stop()


crime_col = df.columns[0]


# 시작 / 종료 연도 선택
years = df.columns[1:]


start_year = st.selectbox(
    "시작 연도",
    years,
    index=0
)


end_year = st.selectbox(
    "종료 연도",
    years,
    index=len(years)-1
)


# 데이터 생성
analysis_df = df[[crime_col, start_year, end_year]].copy()


analysis_df.columns = [
    "범죄유형",
    "시작값",
    "종료값"
]


analysis_df["시작값"] = pd.to_numeric(
    analysis_df["시작값"],
    errors="coerce"
)

analysis_df["종료값"] = pd.to_numeric(
    analysis_df["종료값"],
    errors="coerce"
)


analysis_df = analysis_df.dropna()


# 증감률 계산
analysis_df["증감률(%)"] = (
    (analysis_df["종료값"] - analysis_df["시작값"])
    / analysis_df["시작값"]
    * 100
)


analysis_df = analysis_df.sort_values(
    "증감률(%)",
    ascending=False
)


# 그래프
st.subheader("📊 범죄유형별 증감률")


fig = px.bar(
    analysis_df,
    x="범죄유형",
    y="증감률(%)",
    text=analysis_df["증감률(%)"].round(1),
    title=f"{start_year}년 대비 {end_year}년 변화율",
    template="plotly_white"
)


fig.update_layout(
    title_x=0.5,
    height=600,
    xaxis_tickangle=-45
)


st.plotly_chart(
    fig,
    use_container_width=True
)


# 증가/감소 확인

col1, col2 = st.columns(2)


with col1:
    st.subheader("📈 증가한 범죄")

    increase = analysis_df[
        analysis_df["증감률(%)"] > 0
    ]

    st.dataframe(
        increase,
        use_container_width=True
    )


with col2:
    st.subheader("📉 감소한 범죄")

    decrease = analysis_df[
        analysis_df["증감률(%)"] < 0
    ]

    st.dataframe(
        decrease,
        use_container_width=True
    )


# 전체 데이터
st.subheader("📋 전체 분석 결과")

st.dataframe(
    analysis_df,
    use_container_width=True
)
│      4import streamlit as st
import pandas as pd
import plotly.express as px


st.set_page_config(
    page_title="통계 분석",
    page_icon="📋",
    layout="wide"
)


st.title("📋 청소년 범죄 통계 분석")
st.write("기초 통계량을 활용하여 범죄 데이터의 특징을 분석합니다.")


# 데이터 불러오기
@st.cache_data
def load_data():
    return pd.read_csv("data/juvenile_crime.csv")


try:
    df = load_data()

except:
    st.error("juvenile_crime.csv 파일을 data 폴더에 넣어주세요.")
    st.stop()


crime_col = df.columns[0]


# 숫자 데이터 변환
numeric_df = df.drop(columns=[crime_col])

numeric_df = numeric_df.apply(
    pd.to_numeric,
    errors="coerce"
)


# 전체 통계
st.subheader("📊 전체 데이터 통계")


col1, col2, col3, col4 = st.columns(4)


with col1:
    st.metric(
        "전체 평균",
        round(numeric_df.mean().mean(), 2)
    )


with col2:
    st.metric(
        "최고값",
        round(numeric_df.max().max(), 2)
    )


with col3:
    st.metric(
        "최저값",
        round(numeric_df.min().min(), 2)
    )


with col4:
    st.metric(
        "표준편차",
        round(numeric_df.stack().std(), 2)
    )


st.divider()


# 범죄유형별 평균
st.subheader("📈 범죄유형별 평균")


mean_df = pd.DataFrame({
    "범죄유형": df[crime_col],
    "평균 범죄자율": numeric_df.mean(axis=1)
})


mean_df = mean_df.sort_values(
    "평균 범죄자율",
    ascending=False
)


fig = px.bar(
    mean_df,
    x="범죄유형",
    y="평균 범죄자율",
    text="평균 범죄자율",
    title="범죄유형별 평균 범죄자율",
    template="plotly_white"
)


fig.update_layout(
    title_x=0.5,
    height=600,
    xaxis_tickangle=-45
)


st.plotly_chart(
    fig,
    use_container_width=True
)


# 분포 그래프
st.subheader("📉 범죄자율 분포")


long_df = numeric_df.copy()

long_df["범죄유형"] = df[crime_col]


melt_df = long_df.melt(
    id_vars="범죄유형",
    var_name="연도",
    value_name="범죄자율"
)


box_fig = px.box(
    melt_df,
    x="범죄유형",
    y="범죄자율",
    title="범죄유형별 범죄자율 분포",
    template="plotly_white"
)


box_fig.update_layout(
    height=600,
    xaxis_tickangle=-45
)


st.plotly_chart(
    box_fig,
    use_container_width=True
)


# 표
st.subheader("📋 통계 결과표")

st.dataframe(
    mean_df,
    use_container_width=True
)
│
└── assets/
