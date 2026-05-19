# Homework A4 - 机器视觉与学习算法演示平台（Streamlit）

入口：`app.py`

## 模块
- 最小二乘线性回归（OLS）可视化
- CIFAR-10 子集上的 KNN / 线性分类器概念演示（首次运行会自动下载 CIFAR-10；若网络受限会使用 mock 数据降级展示）

## 本地运行
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Streamlit Community Cloud 部署
1. 将本目录作为一个独立 GitHub 仓库推送
2. 在 Streamlit Community Cloud 新建 App
3. Main file path 填：`app.py`
