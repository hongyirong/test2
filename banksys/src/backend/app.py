import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# 设置页面配置
st.set_page_config(
    page_title="银行数据分析系统",
    page_icon="🏦",
    layout="wide"
)

# 端口配置
PORT = 10010

# 健康检查端点
@st.experimental_memo
def health_check():
    return {"status": "healthy", "service": "banksys"}

# 加载数据
def load_data():
    data_path = Path("C:/workspace/other_data/test_cicd/banksys/data")
    data_files = list(data_path.glob("*.csv"))
    
    data = {}
    for file in data_files:
        try:
            data[file.stem] = pd.read_csv(file)
        except Exception as e:
            st.warning(f"无法加载文件 {file.name}: {e}")
    
    return data

# 主应用
st.title("银行数据分析系统")

# 侧边栏
st.sidebar.title("导航")
page = st.sidebar.selectbox(
    "选择页面",
    ["首页", "数据概览", "数据分析", "健康检查"]
)

# 加载数据
data = load_data()

if page == "首页":
    st.header("系统介绍")
    st.write("这是一个银行数据分析系统，用于分析银行相关数据。")
    st.write("系统功能包括：")
    st.write("- 数据概览：查看数据基本信息")
    st.write("- 数据分析：进行各种数据分析")
    st.write("- 健康检查：检查系统状态")
    
    if data:
        st.header("可用数据")
        for name, df in data.items():
            st.subheader(name)
            st.write(f"行数: {len(df)}")
            st.write(f"列数: {len(df.columns)}")
            st.dataframe(df.head())
    else:
        st.warning("未找到数据文件，请确保数据目录中有CSV文件。")

elif page == "数据概览":
    st.header("数据概览")
    
    if data:
        selected_data = st.selectbox("选择数据集", list(data.keys()))
        df = data[selected_data]
        
        st.subheader(f"{selected_data} 数据概览")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("数据基本信息")
            st.dataframe(df.describe())
        
        with col2:
            st.write("数据类型")
            st.dataframe(df.dtypes.astype(str))
        
        st.write("缺失值情况")
        st.dataframe(df.isnull().sum())
    else:
        st.warning("未找到数据文件，请确保数据目录中有CSV文件。")

elif page == "数据分析":
    st.header("数据分析")
    
    if data:
        selected_data = st.selectbox("选择数据集", list(data.keys()))
        df = data[selected_data]
        
        st.subheader(f"{selected_data} 数据分析")
        
        # 选择分析类型
        analysis_type = st.selectbox(
            "选择分析类型",
            ["分布分析", "相关性分析", "趋势分析"]
        )
        
        if analysis_type == "分布分析":
            numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
            if numeric_cols:
                selected_col = st.selectbox("选择数值列", numeric_cols)
                
                fig, ax = plt.subplots()
                sns.histplot(df[selected_col], ax=ax)
                ax.set_title(f"{selected_col} 分布")
                st.pyplot(fig)
            else:
                st.warning("该数据集没有数值列。")
        
        elif analysis_type == "相关性分析":
            numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
            if len(numeric_cols) >= 2:
                corr = df[numeric_cols].corr()
                
                fig, ax = plt.subplots(figsize=(10, 8))
                sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)
                ax.set_title("相关性矩阵")
                st.pyplot(fig)
            else:
                st.warning("该数据集需要至少2个数值列进行相关性分析。")
        
        elif analysis_type == "趋势分析":
            # 假设数据集有日期列
            date_cols = df.select_dtypes(include=["datetime64"]).columns.tolist()
            if date_cols:
                selected_date_col = st.selectbox("选择日期列", date_cols)
                numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
                
                if numeric_cols:
                    selected_value_col = st.selectbox("选择数值列", numeric_cols)
                    
                    # 按日期排序
                    df_sorted = df.sort_values(selected_date_col)
                    
                    fig, ax = plt.subplots()
                    ax.plot(df_sorted[selected_date_col], df_sorted[selected_value_col])
                    ax.set_title(f"{selected_value_col} 趋势")
                    ax.set_xlabel(selected_date_col)
                    ax.set_ylabel(selected_value_col)
                    plt.xticks(rotation=45)
                    st.pyplot(fig)
                else:
                    st.warning("该数据集没有数值列。")
            else:
                st.warning("该数据集没有日期列。")
    else:
        st.warning("未找到数据文件，请确保数据目录中有CSV文件。")

elif page == "健康检查":
    st.header("健康检查")
    health_status = health_check()
    st.write(health_status)
    st.success("系统运行正常！")