import streamlit as st
from tabs.linear_regression import render_linear_regression
from tabs.image_classification import render_image_classification

# Page configuration
st.set_page_config(
    page_title="机器视觉与学习算法实验室",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for a more professional look
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stApp {
        background-color: #f5f7f9;
    }
    h1 {
        color: #1e3a8a;
    }
    h2 {
        color: #1e40af;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 24px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: #ffffff;
        border-radius: 4px 4px 0px 0px;
        gap: 1px;
        padding-top: 10px;
        padding-bottom: 10px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #eff6ff;
        border-bottom: 2px solid #2563eb;
    }
    </style>
    """, unsafe_allow_html=True)

def main():
    # Sidebar Info
    st.sidebar.title("机器视觉与学习实验室")
    st.sidebar.info("这是一个由资深架构师设计的算法演示平台，涵盖了基础线性回归到复杂的图像分类器原理。")
    
    st.title("🤖 机器视觉与学习算法演示平台")
    st.write("本应用旨在通过交互式可视化，帮助您直观理解机器学习的核心概念。")

    # Main Tabs
    tab1, tab2 = st.tabs(["📊 最小二乘线性回归 (OLS)", "🖼️ KNN 与 线性分类器 (CIFAR)"])

    with tab1:
        render_linear_regression()

    with tab2:
        render_image_classification()

    # Footer
    st.markdown("---")
    st.markdown("Developed with ❤️ for CS and AI enthusiasts.")

if __name__ == "__main__":
    main()
