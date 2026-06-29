import streamlit as st
import plotly.express as px
import tempfile
import os
from agent import ask

st.set_page_config(page_title="AI Business Analyst", layout="wide")
st.title("AI Business Analyst Agent")

# 侧边栏
with st.sidebar:
    st.header("API Key 设置")
    api_key = st.text_input("输入你的 DeepSeek API Key", type="password", placeholder="sk-...")
    st.caption("Key 仅在本次会话中使用，不会被储存")

    st.divider()

    st.header("数据源设置")
    source_type = st.radio("选择数据源类型", ["上传文件","使用默认数据库(仅测试使用)"])

    if source_type == "使用默认数据库(仅测试使用)":
        data_source = "database/northwind.db"
        st.caption("当前使用：Northwind 示例数据库")
    else:
        uploaded_file = st.file_uploader("上传 CSV、DB 或 SQLite 文件", type=["csv", "db", "sqlite"])
        if uploaded_file:
            suffix = "." + uploaded_file.name.split(".")[-1]
            tmp = tempfile.NamedTemporaryFile(delete=False, suffix=suffix)
            tmp.write(uploaded_file.read())
            tmp.close()
            data_source = tmp.name
            st.success(f"已上传：{uploaded_file.name}")
        else:
            data_source = None
            st.warning("请上传文件后再提问")

# 主区域
question = st.text_input("输入你的业务问题", placeholder="例如：哪个产品的总销售额最高？")

if st.button("提交"):
    if api_key:
        os.environ["DEEPSEEK_API_KEY"] = api_key

    if not os.environ.get("DEEPSEEK_API_KEY"):
        st.warning("请先在左侧填入 DeepSeek API Key。")
    elif not question:
        st.warning("请先输入问题。")
    elif data_source is None:
        st.warning("请先上传数据文件。")
    else:
        with st.spinner("分析中..."):
            sql, result, insight = ask(question, data_source=data_source)

        st.subheader("生成的 SQL")
        st.code(sql, language="sql")

        st.subheader("查询结果")
        if result is not None and not result.empty:
            st.dataframe(result, use_container_width=True)

            numeric_cols = result.select_dtypes(include="number").columns.tolist()
            text_cols = result.select_dtypes(exclude="number").columns.tolist()

            if len(numeric_cols) >= 1 and len(text_cols) >= 1 and len(result) > 1:
                meaningful_numeric = [c for c in numeric_cols if not c.lower().endswith("id")]
                y_col = meaningful_numeric[0] if meaningful_numeric else numeric_cols[0]
                x_col = text_cols[0]

                # 判断是否为时间序列
                time_keywords = ["month", "year", "date", "time", "quarter", "week", "日", "月", "年", "季"]
                is_time_series = any(kw in x_col.lower() for kw in time_keywords)

                st.subheader("数据图表")

                if is_time_series:
                    fig = px.line(
                        result,
                        x=x_col,
                        y=y_col,
                        title=question,
                        markers=True,
                        labels={y_col: "", x_col: ""}
                    )
                    fig.update_traces(line_color="#1f77b4", line_width=2)
                else:
                    fig = px.bar(
                        result.sort_values(y_col, ascending=True),
                        x=y_col,
                        y=x_col,
                        orientation="h",
                        title=question,
                        color=y_col,
                        color_continuous_scale="Blues",
                        labels={y_col: "", x_col: ""}
                    )
                    fig.update_layout(coloraxis_showscale=False)

                fig.update_layout(
                    plot_bgcolor="white",
                    showlegend=False,
                    xaxis=dict(showgrid=True, gridcolor="#eeeeee"),
                    yaxis=dict(showgrid=False),
                    margin=dict(l=20, r=20, t=40, b=20)
                )
                st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("查询结果为空或执行失败。")

        st.subheader("业务洞察")
        st.info(insight)