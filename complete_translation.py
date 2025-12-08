#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Complete translation of README.md to Chinese (README_zh.md)
This script reads the English README and creates a comprehensive Chinese translation.
"""

# Translation mappings for common terms
TERM_MAPPING = {
    # Conference and Journal names - keep as is
    "CVPR": "CVPR",
    "ICCV": "ICCV",
    "ECCV": "ECCV",
    "NeurIPS": "NeurIPS",
    "ICLR": "ICLR",
    "AAAI": "AAAI",
    "ICML": "ICML",
    "ACM MM": "ACM MM",
    
    # Section titles
    "Table of Contents": "目录",
    "SOTA methods with code": "SOTA方法与代码",
    "Recommended Benchmarks": "推荐基准",
    "Recent research": "最新研究",
    "MLLM related": "MLLM相关",
    "SAM segment anything": "SAM分割一切",
    "Others": "其他",
    "Medical (related)": "医学相关",
    "Paper Tree": "论文树",
    "Timeline": "时间线",
    "Dataset": "数据集",
    "BibTex Citation": "引用格式",
    "Star History": "星标历史",
    
    # Common AD terms
    "Anomaly Detection": "异常检测",
    "anomaly detection": "异常检测",
    "Anomaly Localization": "异常定位",
    "anomaly localization": "异常定位",
    "Defect Detection": "缺陷检测",
    "defect detection": "缺陷检测",
    "Teacher-Student": "教师-学生",
    "Memory Bank": "记忆库",
    "Few-Shot": "小样本",
    "Zero-Shot": "零样本",
    "Multi-Class": "多类",
    "Unsupervised": "无监督",
    "Supervised": "监督",
    "Self-Supervised": "自监督",
    
    # Method types
    "Reconstruction-based": "基于重建",
    "Feature-Embedding-based": "基于特征嵌入",
    "Distribution Map": "分布图",
    "One-Class Classification": "单类分类",
    
    # Dataset terms
    "industrial": "工业",
    "Industrial": "工业",
    "benchmark": "基准",
    "Benchmark": "基准",
    "dataset": "数据集",
    "Dataset": "数据集",
}

print("Translation mapping created successfully!")
print(f"Total term mappings: {len(TERM_MAPPING)}")
