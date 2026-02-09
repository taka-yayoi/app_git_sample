import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="Databricks App Sample",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Databricks App サンプル")
st.write("これはDatabricks Apps上で動作するStreamlitアプリのサンプルです。")

# サイドバー
st.sidebar.header("設定")
num_points = st.sidebar.slider("データポイント数", 10, 100, 50)
chart_type = st.sidebar.selectbox("グラフタイプ", ["折れ線グラフ", "棒グラフ", "散布図"])

# サンプルデータ生成
@st.cache_data
def generate_data(n):
    return pd.DataFrame({
        "日付": pd.date_range(start="2024-01-01", periods=n, freq="D"),
        "売上": np.random.randint(100, 1000, n),
        "利益": np.random.randint(10, 200, n),
        "カテゴリ": np.random.choice(["A", "B", "C"], n)
    })

data = generate_data(num_points)

# メトリクス表示
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("総売上", f"¥{data['売上'].sum():,}")
with col2:
    st.metric("総利益", f"¥{data['利益'].sum():,}")
with col3:
    st.metric("平均売上", f"¥{data['売上'].mean():.0f}")

# グラフ表示
st.subheader("データ可視化")

if chart_type == "折れ線グラフ":
    st.line_chart(data.set_index("日付")[["売上", "利益"]])
elif chart_type == "棒グラフ":
    st.bar_chart(data.set_index("日付")[["売上", "利益"]])
else:
    st.scatter_chart(data, x="売上", y="利益", color="カテゴリ")

# データテーブル
st.subheader("データテーブル")
st.dataframe(data, use_container_width=True)

# フッター
st.divider()
st.caption("Powered by Databricks Apps & Streamlit")
