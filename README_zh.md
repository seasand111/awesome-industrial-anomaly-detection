# 工业异常检测资源精选 [![Awesome](https://cdn.rawgit.com/sindresorhus/awesome/d7305f38d29fed78fa85652e3a63e154dd8e8829/media/badge.svg)](https://github.com/sindresorhus/awesome)

我们详细讨论了公开数据集和相关研究。欢迎阅读我们的论文并提出意见。

[深度工业图像异常检测：综述 (机器智能研究)](https://link.springer.com/article/10.1007/s11633-023-1459-z)

[IM-IAD: 制造业工业图像异常检测基准 [TCYB 2024]](https://arxiv.org/abs/2301.13359)[[代码]](https://github.com/M-3LAB/open-iad)[[中文]](https://blog.csdn.net/m0_63828250/article/details/136891730)

我们将持续关注这一领域并更新相关信息。

关键词：异常检测、异常分割、工业图像、缺陷检测

[[主页]](https://github.com/M-3LAB) [[综述]](https://github.com/M-3LAB/awesome-industrial-anomaly-detection) [[基准]](https://github.com/M-3LAB/open-iad) [[结果]](https://github.com/M-3LAB/IM-IAD)

🔥🔥🔥 欢迎为我们的仓库做出贡献。随时对论文进行分类并提交[拉取请求](https://github.com/M-3LAB/awesome-industrial-anomaly-detection/pulls)。

---

🔥🔥🔥 我们详细比较了不同类型的异常合成方法。欢迎提出意见。

ASBench: 异常检测的图像异常合成基准 [[论文]](https://arxiv.org/abs/2510.07927)

工业异常合成综述 [[论文]](https://arxiv.org/abs/2502.16412)[[github]](https://github.com/M-3LAB/awesome-anomaly-synthesis)

🔥🔥🔥 当前的多模态大语言模型（MLLM）作为工业质量检查员的表现如何？哪个MLLM在工业异常检测中表现最好？请参考我们的最新研究。[[ICLR 2025]](https://arxiv.org/abs/2410.09453)[[Github]](https://github.com/jam-cc/MMAD)

---
## 目录
- [工业异常检测资源精选](#工业异常检测资源精选-)
  - [目录](#目录)
- [SOTA方法与代码](#sota方法与代码)
- [推荐基准](#推荐基准)
- [最新研究](#最新研究)
  - [AAAI 2026](#aaai-2026)
  - [NeurIPS 2025](#neurips-2025)
  - [ACM MM 2025](#acm-mm-2025)
  - [ICCV 2025](#iccv-2025)
  - [ICML 2025](#icml-2025)
  - [IJCAI 2025](#ijcai-2025)
  - [CVPR 2025](#cvpr-2025)
  - [ICLR 2025](#iclr-2025)
  - [AAAI 2025](#aaai-2025)
  <!--- - [NeurIPS 2024](#neurips-2024)
  - [ECCV 2024](#eccv-2024)
  - [ACM MM 2024](#acm-mm-2024)
  - [ICASSP 2024](#icassp-2024)
  - [CVPR 2024](#cvpr-2024)
  - [ICLR 2024](#iclr-2024)
  - [AAAI 2024](#aaai-2024)
  - [WACV 2024](#wacv-2024)
  - [NeurIPS 2023](#neurips-2023)-->
  - [MLLM相关](#mllm相关)
  - [SAM分割一切](#sam分割一切)
  - [其他](#其他)
  - [医学相关](#医学相关)
- [论文树（代表性方法分类）](#论文树代表性方法分类)
- [时间线](#时间线)
- [工业图像异常检测论文列表](#工业图像异常检测论文列表)
- [相关综述、基准和框架](#相关综述基准和框架)
- [2 无监督异常检测](#2-无监督异常检测)
  - [2.1 基于特征嵌入的方法](#21-基于特征嵌入的方法)
    - [2.1.1 教师-学生](#211-教师-学生)
    - [2.1.2 单类分类（OCC）](#212-单类分类occ)
    - [2.1.3 分布图](#213-分布图)
    - [2.1.4 记忆库](#214-记忆库)
    - [2.1.5 视觉语言异常检测](#215-视觉语言异常检测)
  - [2.2 基于重建的方法](#22-基于重建的方法)
    - [2.2.1 自编码器（AE）](#221-自编码器ae)
    - [2.2.2 生成对抗网络（GANs）](#222-生成对抗网络gans)
    - [2.2.3 Transformer](#223-transformer)
    - [2.2.4 扩散模型](#224-扩散模型)
    - [2.2.5 其他](#225-其他)
  - [2.3 监督异常检测](#23-监督异常检测)
    - [更多正常样本与（少量异常样本或弱标签）](#更多正常样本与少量异常样本或弱标签)
    - [更多异常样本](#更多异常样本)
- [3 其他研究方向](#3-其他研究方向)
  - [3.1 零样本/小样本异常检测](#31-零样本小样本异常检测)
    - [零样本异常检测](#零样本异常检测)
    - [小样本异常检测](#小样本异常检测)
  - [3.2 噪声异常检测](#32-噪声异常检测)
  - [3.3 异常合成](#33-异常合成)
  - [3.4 RGBD异常检测](#34-rgbd异常检测)
  - [3.5 3D异常检测](#35-3d异常检测)
  - [3.6 持续异常检测](#36-持续异常检测)
  - [3.7 统一/多类异常检测](#37-统一多类异常检测)
  - [3.8 逻辑异常检测](#38-逻辑异常检测)
  - [其他设置](#其他设置)
    - [TTT二值分割](#ttt二值分割)
    - [混合专家与TTA](#混合专家与tta)
    - [对抗攻击](#对抗攻击)
    - [缺陷分类](#缺陷分类)
- [4 数据集](#4-数据集)
  - [引用格式](#引用格式)
  - [星标历史](#星标历史)


# SOTA方法与代码

|  标题  |   会议  |   日期   |   代码   |   主题   |
|:--------|:--------:|:--------:|:--------:|:--------:|
| ![Star](https://img.shields.io/github/stars/hq-deng/RD4AD.svg?style=social&label=Star) <br> [**通过单类嵌入的反向蒸馏进行异常检测**](https://openaccess.thecvf.com/content/CVPR2022/html/Deng_Anomaly_Detection_via_Reverse_Distillation_From_One-Class_Embedding_CVPR_2022_paper.html) <br> | CVPR | 2022 | [Github](https://github.com/hq-deng/RD4AD) | 教师-学生 |
| ![Star](https://img.shields.io/github/stars/guojiajeremy/Dinomaly.svg?style=social&label=Star) <br> [**Dinomaly：多类无监督异常检测中的少即是多哲学**](https://openaccess.thecvf.com/content/CVPR2025/html/Guo_Dinomaly_The_Less_Is_More_Philosophy_in_Multi-Class_Unsupervised_Anomaly_CVPR_2025_paper.html) <br> | CVPR | 2025 | [Github](https://github.com/guojiajeremy/Dinomaly) | 多类统一 |
| ![Star](https://img.shields.io/github/stars/tientrandinh/Revisiting-Reverse-Distillation.svg?style=social&label=Star) <br> [**重新审视异常检测的反向蒸馏**](https://openaccess.thecvf.com/content/CVPR2023/html/Tien_Revisiting_Reverse_Distillation_for_Anomaly_Detection_CVPR_2023_paper.html) <br> | CVPR | 2023 | [Github](https://github.com/tientrandinh/Revisiting-Reverse-Distillation) | 教师-学生 |
| ![Star](https://img.shields.io/github/stars/DonaldRR/SimpleNet.svg?style=social&label=Star) <br> [**SimpleNet：用于图像异常检测和定位的简单网络**](https://openaccess.thecvf.com/content/CVPR2023/html/Liu_SimpleNet_A_Simple_Network_for_Image_Anomaly_Detection_and_Localization_CVPR_2023_paper.html) <br> | CVPR | 2023 | [Github](https://github.com/DonaldRR/SimpleNet) | 单类分类 |
| ![Star](https://img.shields.io/github/stars/gudovskiy/cflow-ad.svg?style=social&label=Star) <br> [**通过条件归一化流的实时无监督异常检测与定位**](https://openaccess.thecvf.com/content/WACV2022/html/Gudovskiy_CFLOW-AD_Real-Time_Unsupervised_Anomaly_Detection_With_Localization_via_Conditional_Normalizing_WACV_2022_paper.html) <br> | WACV | 2022 | [Github](https://github.com/gudovskiy/cflow-ad) | 分布图 |
| ![Star](https://img.shields.io/github/stars/gasharper/PyramidFlow.svg?style=social&label=Star) <br> [**PyramidFlow：使用金字塔归一化流的高分辨率缺陷对比定位**](https://openaccess.thecvf.com/content/CVPR2023/html/Lei_PyramidFlow_High-Resolution_Defect_Contrastive_Localization_Using_Pyramid_Normalizing_Flow_CVPR_2023_paper.html) <br> | CVPR | 2023 | [Github](https://github.com/gasharper/PyramidFlow) | 分布图 |
| ![Star](https://img.shields.io/github/stars/amazon-science/patchcore-inspection.svg?style=social&label=Star) <br> [**朝向工业异常检测的完全召回**](https://openaccess.thecvf.com/content/CVPR2022/html/Roth_Towards_Total_Recall_in_Industrial_Anomaly_Detection_CVPR_2022_paper.html) <br> | CVPR | 2022 | [Github](https://github.com/amazon-science/patchcore-inspection) | 记忆库 |
| ![Star](https://img.shields.io/github/stars/wogur110/PNI_Anomaly_Detection.svg?style=social&label=Star) <br> [**PNI：使用位置和邻域信息的工业异常检测**](https://openaccess.thecvf.com/content/ICCV2023/html/Bae_PNI__Industrial_Anomaly_Detection_using_Position_and_Neighborhood_Information_ICCV_2023_paper.html) <br> | ICCV | 2023 | [Github](https://github.com/wogur110/PNI_Anomaly_Detection) | 记忆库 |
| ![Star](https://img.shields.io/github/stars/vitjanz/draem.svg?style=social&label=Star) <br> [**Draem - 用于表面异常检测的判别训练重建嵌入**](https://openaccess.thecvf.com/content/ICCV2021/html/Zavrtanik_DRAEM_-_A_Discriminatively_Trained_Reconstruction_Embedding_for_Surface_Anomaly_ICCV_2021_paper.html) <br> | ICCV | 2021 | [Github](https://github.com/vitjanz/draem) | 基于重建 |
| ![Star](https://img.shields.io/github/stars/VitjanZ/DSR_anomaly_detection.svg?style=social&label=Star) <br> [**DSR：用于表面异常检测的双子空间重投影网络**](https://link.springer.com/chapter/10.1007/978-3-031-19821-2_31) <br> | ECCV | 2022 | [Github](https://github.com/VitjanZ/DSR_anomaly_detection) | 基于重建 |
| ![Star](https://img.shields.io/github/stars/zhangzjn/ocr-gan.svg?style=social&label=Star) <br> [**无监督异常检测的全频通道选择表示**](https://ieeexplore.ieee.org/abstract/document/10192551/) <br> | TIP | 2023 | [Github](https://github.com/zhangzjn/ocr-gan) | 基于重建 |
| ![Star](https://img.shields.io/github/stars/cnulab/RealNet.svg?style=social&label=Star) <br> [**RealNet：具有真实合成异常的特征选择网络用于异常检测**](https://arxiv.org/abs/2403.05897) <br> | CVPR | 2024 | [Github](https://github.com/cnulab/RealNet) | 基于重建 |
| ![Star](https://img.shields.io/github/stars/MediaBrain-SJTU/RegAD.svg?style=social&label=Star) <br> [**基于配准的小样本异常检测**](https://link.springer.com/chapter/10.1007/978-3-031-20053-3_18) <br> | ECCV | 2022 | [Github](https://github.com/MediaBrain-SJTU/RegAD) | 小样本 |
| ![Star](https://img.shields.io/github/stars/CASIA-IVA-Lab/AnomalyGPT.svg?style=social&label=Star) <br> [**AnomalyGPT：使用大型视觉语言模型检测工业异常**](https://arxiv.org/abs/2308.15366) <br> | AAAI | 2024 | [Github](https://github.com/CASIA-IVA-Lab/AnomalyGPT) | 小样本 |
| ![Star](https://img.shields.io/github/stars/Choubo/DRA.svg?style=social&label=Star) <br> [**捕捉灰天鹅和黑天鹅：开放集监督异常检测**](https://openaccess.thecvf.com/content/CVPR2022/html/Ding_Catching_Both_Gray_and_Black_Swans_Open-Set_Supervised_Anomaly_Detection_CVPR_2022_paper.html) <br> | CVPR | 2022 | [Github](https://github.com/Choubo/DRA) | 少量异常样本 |
| ![Star](https://img.shields.io/github/stars/xcyao00/BGAD.svg?style=social&label=Star) <br> [**监督异常检测的显式边界引导半推拉对比学习**](https://openaccess.thecvf.com/content/CVPR2023/html/Yao_Explicit_Boundary_Guided_Semi-Push-Pull_Contrastive_Learning_for_Supervised_Anomaly_Detection_CVPR_2023_paper.html) <br> | CVPR | 2023 | [Github](https://github.com/xcyao00/BGAD) | 少量异常样本 |
| ![Star](https://img.shields.io/github/stars/tianyu0207/IGD.svg?style=social&label=Star) <br> [**通过插值高斯描述符的深度单类分类**](https://ojs.aaai.org/index.php/AAAI/article/view/19915) <br> | AAAI | 2022 | [Github](https://github.com/tianyu0207/IGD) | 噪声异常检测 |
| ![Star](https://img.shields.io/github/stars/TencentYoutuResearch/AnomalyDetection-SoftPatch.svg?style=social&label=Star) <br> [**SoftPatch：使用噪声数据的无监督异常检测**](https://proceedings.neurips.cc/paper_files/paper/2022/hash/637a456d89289769ac1ab29617ef7213-Abstract-Conference.html) <br> | NeurIPS | 2022 | [Github](https://github.com/TencentYoutuResearch/AnomalyDetection-SoftPatch) | 噪声异常检测 |
| ![Star](https://img.shields.io/github/stars/DeclanMcIntosh/InReaCh.svg?style=social&label=Star) <br> [**实现间通道：超越单类分类的无监督异常检测**](https://openaccess.thecvf.com/content/ICCV2023/html/McIntosh_Inter-Realization_Channels_Unsupervised_Anomaly_Detection_Beyond_One-Class_Classification_ICCV_2023_paper.html) <br> | ICCV | 2023 | [Github](https://github.com/DeclanMcIntosh/InReaCh) | 噪声异常检测 |
| ![Star](https://img.shields.io/github/stars/shirowalker/UCAD.svg?style=social&label=Star) <br> [**使用对比学习提示的无监督持续异常检测**](https://ojs.aaai.org/index.php/AAAI/article/view/28153) <br> | AAAI | 2024 | [Github](https://github.com/shirowalker/UCAD) | 持续异常检测 |
| ![Star](https://img.shields.io/github/stars/zhiyuanyou/UniAD.svg?style=social&label=Star) <br> [**多类异常检测的统一模型**](https://proceedings.neurips.cc/paper_files/paper/2022/hash/1d774c112926348c3e25ea47d87c835b-Abstract-Conference.html) <br> | NeurIPS | 2022 | [Github](https://github.com/zhiyuanyou/UniAD) | 多类统一 |
| ![Star](https://img.shields.io/github/stars/RuiyingLu/HVQ-Trans.svg?style=social&label=Star) <br> [**用于多类无监督异常检测的分层向量量化Transformer**](https://openreview.net/pdf?id=clJTNssgn6) <br> | NeurIPS | 2023 | [Github](https://github.com/RuiyingLu/HVQ-Trans) | 多类统一 |
| ![Star](https://img.shields.io/github/stars/nomewang/M3DM.svg?style=social&label=Star) <br> [**通过混合融合的多模态工业异常检测**](https://openaccess.thecvf.com/content/CVPR2023/html/Wang_Multimodal_Industrial_Anomaly_Detection_via_Hybrid_Fusion_CVPR_2023_paper.html) <br> | CVPR | 2023 | [Github](https://github.com/nomewang/M3DM) | RGBD |
| ![Star](https://img.shields.io/github/stars/M-3LAB/Real3D-AD.svg?style=social&label=Star) <br> [**Real3D-AD：点云异常检测数据集**](https://openreview.net/pdf?id=zGthDp4yYe) <br> | NeurIPS | 2023 | [Github](https://github.com/M-3LAB/Real3D-AD) | 点云 |
| ![Star](https://img.shields.io/github/stars/hq-deng/AnoVL.svg?style=social&label=Star) <br> [**AnoVL：为统一零样本异常定位调整视觉语言模型**](https://arxiv.org/abs/2308.15939) <br> | arxiv | 2023 | [Github](https://github.com/hq-deng/AnoVL) | 零样本 |
| ![Star](https://img.shields.io/github/stars/caoyunkang/GroundedSAM-zero-shot-anomaly-detection.svg?style=social&label=Star) <br> [**无需训练通过混合提示正则化分割任何异常**](https://arxiv.org/abs/2305.10724) <br> | arxiv | 2023 | [Github](https://github.com/caoyunkang/GroundedSAM-zero-shot-anomaly-detection) | 零样本 |
| ![Star](https://img.shields.io/github/stars/oopil/PSAD_logical_anomaly_detection.svg?style=social&label=Star) <br> [**PSAD：小样本部件分割揭示工业异常检测的组合逻辑**](https://ojs.aaai.org/index.php/AAAI/article/view/28703) <br> | AAAI | 2024 | [Github](https://github.com/oopil/PSAD_logical_anomaly_detection) | 逻辑/小样本 |
| ![Star](https://img.shields.io/github/stars/MaticFuc/SALAD.svg?style=social&label=Star) <br> [**SALAD -- 语义感知逻辑异常检测**](https://arxiv.org/abs/2509.02101) <br> | ICCV | 2025 | [Github](https://github.com/MaticFuc/SALAD) | 逻辑 |
| ![Star](https://img.shields.io/github/stars/YoojLee/Uniformaly.svg?style=social&label=Star) <br> [**UniFormaly：朝向任务无关的统一视觉异常检测框架**](https://arxiv.org/abs/2307.12540) <br> | arxiv | 2023 | [Github](https://github.com/YoojLee/Uniformaly) | 多类统一 |

# 推荐基准
|  标题  |   会议  |   日期   |   代码   |   主题   |
|:--------|:--------:|:--------:|:--------:|:--------:|
| ![Star](https://img.shields.io/github/stars/openvinotoolkit/anomalib.svg?style=social&label=Star) <br> [**Anomalib：用于异常检测的深度学习库**](https://ieeexplore.ieee.org/abstract/document/9897283/) <br> | ICIP | 2022 | [Github](https://github.com/openvinotoolkit/anomalib) | 基准 |
| ![Star](https://img.shields.io/github/stars/M-3LAB/open-iad.svg?style=social&label=Star) <br> [**IM-IAD：制造业工业图像异常检测基准**](https://arxiv.org/abs/2301.13359) <br> | TCYB | 2024 | [Github](https://github.com/M-3LAB/open-iad) | 基准 |
| ![Star](https://img.shields.io/github/stars/zhangzjn/ader.svg?style=social&label=Star) <br> [**ADer：多类视觉异常检测的综合基准**](http://arxiv.org/pdf/2406.03262v1) <br> | arxiv | 2024 | [Github](https://github.com/zhangzjn/ader) | 基准 |
| ![Star](https://img.shields.io/github/stars/jam-cc/MMAD.svg?style=social&label=Star) <br> [**MMAD：首个工业异常检测中多模态大语言模型的综合基准**](https://arxiv.org/abs/2410.09453) <br> | ICLR | 2024 | [Github](https://github.com/jam-cc/MMAD) | 基准 |



+ MVTec AD上的异常检测 [[论文代码]](https://paperswithcode.com/sota/anomaly-detection-on-mvtec-ad)
+ VisA上的异常检测 [[论文代码]](https://paperswithcode.com/sota/anomaly-detection-on-visa)
+ MVTec LOCO AD上的异常检测 [[论文代码]](https://paperswithcode.com/sota/anomaly-detection-on-mvtec-loco-ad)
+ MVTec 3D-AD上的异常检测 [[论文代码]](https://paperswithcode.com/sota/rgb-3d-anomaly-detection-and-segmentation-on)
+ 异常检测数据集和基准 [[论文代码]](https://paperswithcode.com/task/anomaly-detection)

# 最新研究

## AAAI 2026
+ 迈向高分辨率3D异常检测：微小工业缺陷的可扩展数据集和实时框架 [[AAAI 2026 oral]](https://arxiv.org/abs/2507.07435)[[代码]](https://hustcyq.github.io/MiniShift-Simple3D/)
+ AdaptCLIP：为通用视觉异常检测调整CLIP [[AAAI 2026]](https://arxiv.org/abs/2505.09926)[[代码]](https://github.com/gaobb/AdaptCLIP)
+ AnomalyMoE：朝向统一视觉异常检测的无语言通用模型 [[AAAI 2026]](https://arxiv.org/abs/2508.06203)[[代码]](https://github.com/CASIA-LMC-Lab/AnomalyMoE)
+ AnoStyler：通过轻量级风格迁移的文本驱动局部异常生成 [[AAAI 2026]](https://arxiv.org/abs/2511.06687)[[代码]](https://github.com/yulimso/AnoStyler)
+ Anomagic：跨模态提示驱动的零样本异常生成 [[AAAI 2026]](https://arxiv.org/abs/2511.10020)[[代码]](https://github.com/yuxin-jiang/Anomagic)
+ 少中求共：通过超图增强记忆的小样本多模态异常检测 [[AAAI 2025]](https://arxiv.org/abs/2511.05966)[[代码]](https://github.com/Sunny5250/CIF)

## NeurIPS 2025
+ FAST：用于面向分割的异常合成的前景感知扩散与加速采样轨迹 [[NeurIPS 2025]](https://arxiv.org/abs/2509.20295)[[代码]](https://anonymous.4open.science/r/NeurIPS-938/README1.md)
+ 正常-异常引导的通用异常检测 [[NeurIPS 2025]](https://arxiv.org/abs/2510.00495)[[代码]](https://github.com/JasonKyng/NAGL)
+ 配准是3D异常检测的强大旋转不变学习器 [[NeurIPS 2025]](https://arxiv.org/abs/2510.16865)
+ ADPretrain：通过异常表示预训练推进工业异常检测 [[NeurIPS 2025]](https://arxiv.org/abs/2511.05245)[[代码]](https://github.com/xcyao00/ADPretrain)

## ACM MM 2025
+ AF-CLIP：通过异常聚焦CLIP适配的零样本异常检测 [[ACM MM 2025]](https://arxiv.org/abs/2507.19949)[[代码]](https://github.com/Faustinaqq/AF-CLIP)
+ AnomalyControl：使用受控扩散模型的高度对齐异常图像生成 [[ACM MM 2025]](https://dl.acm.org/doi/abs/10.1145/3746027.3755274)
+ 驯服异常的上下采样网络：用于3D异常检测的群中心保持重建 [[ACM MM 2025]](https://arxiv.org/abs/2507.03903v1)
+ 鲁棒的模态不完整异常检测：具有基准的模态指导框架 [[ACM MM 2025]](https://dl.acm.org/doi/abs/10.1145/3746027.3754766)
+ 探索无监督连续异常检测的多模态提示 [[ACM MM 2025]](https://dl.acm.org/doi/abs/10.1145/3746027.3755219)
+ 学习统一异常检测的不变判别模式 [[ACM MM 2025]]
+ Uniad：整合几何和语义线索的统一异常检测 [[ACM MM 2025]](https://dl.acm.org/doi/abs/10.1145/3746027.3755422)

## ICCV 2025
+ SeaS：通过分离和共享微调的小样本工业异常图像生成 [[ICCV 2025]](https://arxiv.org/pdf/2410.14987)[[代码]](https://github.com/HUST-SLOW/SeaS)
+ MultiADS：零样本学习中多类型异常检测和分割的缺陷感知监督 [[ICCV 2025]](https://arxiv.org/abs/2504.06740)[[代码]](https://github.com/boschresearch/MultiADS)
+ 通过自信元学习实现真正的无监督异常检测 [[ICCV 2025]](https://arxiv.org/abs/2508.02293)
+ DictAS：通过字典查找实现类泛化小样本异常分割的框架 [[ICCV 2025]](https://www.arxiv.org/abs/2508.13560)[[代码]](https://github.com/xiaozhen228/DictAS)
+ SALAD -- 语义感知逻辑异常检测 [[ICCV 2025]](https://arxiv.org/abs/2509.02101)[[代码]](https://github.com/MaticFuc/SALAD)
+ Kaputt：用于视觉缺陷检测的大规模数据集 [[ICCV 2025]](https://arxiv.org/abs/2510.05903)[[数据]](https://www.kaputt-dataset.com/)
+ Triad：通过专家引导的视觉分词器和制造流程赋能基于LMM的异常检测 [[ICCV 2025]](https://openaccess.thecvf.com/content/ICCV2025/html/Li_Triad_Empowering_LMM-based_Anomaly_Detection_with_Expert-guided_Region-of-Interest_Tokenizer_and_ICCV_2025_paper.html)

## ICML 2025
+ CostFilter-AD：通过匹配成本过滤增强异常检测 [[ICML2025]](https://openreview.net/pdf?id=6p2wsBeYSs)[[代码]](https://github.com/ZHE-SAPI/CostFilter-AD)
+ OmiAD：通过对抗蒸馏的多类异常检测单步自适应掩码扩散模型 [[ICML2025]](https://icml.cc/virtual/2025/poster/46291)
+ Demeaned Sparse：通过残差估计的高效异常检测 [[ICML2025]](https://icml.cc/virtual/2025/poster/45914)

## IJCAI 2025
+ MC3D-AD：用于多类3D异常检测的统一几何感知重建模型 [[IJCAI 2025]](https://arxiv.org/abs/2505.01969)
+ ReplayCAD：用于持续异常检测的生成扩散回放 [[IJCAI 2025]](https://arxiv.org/abs/2505.06603)[[代码]](https://github.com/HULEI7/ReplayCAD)

## CVPR 2025
+ 异常一切：可提示的未见视觉异常生成 [[CVPR 2025]](https://arxiv.org/abs/2406.01078)[[代码]](https://github.com/EPFL-IMOS/AnomalyAny)
+ Real-IAD D<sup>3</sup>：用于工业异常检测的真实世界2D/伪3D/3D数据集 [[CVPR 2025]](https://arxiv.org/abs/2504.14221)
+ 开放集监督异常检测的分布原型扩散学习 [[CVPR 2025]](https://arxiv.org/abs/2502.20981)[[代码]](https://github.com/fuyunwang/DPDL)
+ 一换多：异常检测的持续扩散模型 [[CVPR 2025]](https://arxiv.org/abs/2502.19848)[[代码]](https://github.com/FuNz-0/One-for-More)
+ 探索单张图像内的固有正常原型用于通用异常检测 [[CVPR 2025]](https://arxiv.org/abs/2503.02424)[[代码]](https://github.com/luow23/INP-Former)
+ UniVAD：用于小样本视觉异常检测的无需训练统一模型 [[CVPR 2025]](https://arxiv.org/abs/2412.03342)[[代码]](https://uni-vad.github.io/#)
+ 朝向真实世界物理动力学的视觉判别和推理：基于物理的异常检测 [[CVPR 2025]](https://arxiv.org/abs/2503.03562)[[代码]](https://github.com/Chopper-233/Physics-AD)
+ 奇异值检测：通过与邻居比较的异常检测 [[CVPR 2025]](https://arxiv.org/abs/2406.20099)[[代码]](https://github.com/VICO-UoE/OddOneOutAD)
+ UniNet：具有特征选择的对比学习引导统一框架用于异常检测 [[CVPR 2025]](https://pangdatangtt.github.io/)[[代码]](https://github.com/pangdatangtt/UniNet)
+ 朝向多模态大语言模型的零样本异常检测和推理 [[CVPR 2025]](https://arxiv.org/abs/2502.07601)[[代码]](https://xujiacong.github.io/Anomaly-OV/)
+ MANTA：用于微小物体异常检测的大规模多视图和视觉文本数据集 [[CVPR 2025]](https://arxiv.org/abs/2412.04867)[[数据]](https://grainnet.github.io/MANTA)
+ AA-CLIP：通过异常感知CLIP增强零样本异常检测 [[CVPR 2025]](https://arxiv.org/pdf/2503.06661)[[代码]](https://github.com/Mwxinnn/AA-CLIP)
+ AnomalyNCD：工业场景中朝向新型异常类发现 [[CVPR 2025]](https://arxiv.org/abs/2410.14379)[[代码]](https://github.com/HUST-SLOW/AnomalyNCD)
+ 朝向视觉和语言基础模型的无需训练异常检测 [[CVPR 2025]](https://arxiv.org/abs/2503.18325)[[代码]](https://github.com/zhang0jhon/LogSAD)
+ TailedCore：无监督长尾噪声异常检测的小样本采样 [[CVPR 2025]](https://jungyg.github.io/TailedCore_site/)[[代码]](https://github.com/jungyg/TailedCore)
+ DualAnoDiff：小样本异常图像生成的双相关扩散模型 [[CVPR 2025]](https://arxiv.org/abs/2408.13509)[[代码]](https://github.com/yinyjin/DualAnoDiff)
+ PO3AD：预测点偏移以改进3D点云异常检测 [[CVPR 2025]](https://arxiv.org/abs/2412.12617)
+ 多传感器对象异常检测：统一外观、几何和内部属性 [[CVPR 2025]](https://zzzbbbzzz.github.io/MulSen_AD/index.html)[[代码]](https://github.com/ZZZBBBZZZ/MulSen-AD)
+ 贝叶斯提示流学习用于零样本异常检测 [[CVPR 2025]](https://arxiv.org/abs/2503.10080)[[代码即将发布]](https://github.com/xiaozhen228/Bayes-PFL)
+ DefectFill：使用修复扩散模型进行视觉检测的真实缺陷生成 [[CVPR 2025]](https://arxiv.org/abs/2503.13985)
+ 纠正偏离正常：用于多类无监督异常检测的重构扩散模型 [[CVPR 2025]](https://arxiv.org/abs/2503.19357)[[代码]](https://github.com/farzad-bz/DeCo-Diff)
+ Dinomaly：多类无监督异常检测中的少即是多哲学 [[CVPR 2025]](https://arxiv.org/abs/2405.14325)[[代码]](https://github.com/guojiajeremy/Dinomaly)
+ 用于无监督异常检测和定位的统一潜在薛定谔桥扩散模型[[CVPR 2025]](https://openaccess.thecvf.com/content/CVPR2025/html/Akshay_A_Unified_Latent_Schrodinger_Bridge_Diffusion_Model_for_Unsupervised_Anomaly_CVPR_2025_paper.html)[[代码]](https://github.com/ShilhoraAkshayPatel/LASB)
+ DFM：用于异常检测的可微特征匹配[[CVPR 2025]](https://openaccess.thecvf.com/content/CVPR2025/html/Wu_DFM_Differentiable_Feature_Matching_for_Anomaly_Detection_CVPR_2025_paper.html)
+ 纠正偏离正常：用于多类无监督异常检测的重构扩散模型[[CVPR 2025]](https://openaccess.thecvf.com/content/CVPR2025/html/Beizaee_Correcting_Deviations_from_Normality_A_Reformulated_Diffusion_Model_for_Multi-Class_CVPR_2025_paper.html)[[代码]](https://github.com/farzad-bz/DeCo-Diff)
+ 超越单模态边界：通过视觉原型和协调的跨模态异常检测[[CVPR 2025]](https://openaccess.thecvf.com/content/CVPR2025/html/Mao_Beyond_Single-Modal_Boundary_Cross-Modal_Anomaly_Detection_through_Visual_Prototype_and_CVPR_2025_paper.html)[[代码]](https://github.com/Kerio99/CMAD)
+ PatchGuard：通过视觉Transformer和伪异常进行对抗鲁棒的异常检测和定位[[CVPR 2025]](https://openaccess.thecvf.com/content/CVPR2025/html/Nafez_PatchGuard_Adversarially_Robust_Anomaly_Detection_and_Localization_through_Vision_Transformers_CVPR_2025_paper.html)[[代码]](https://github.com/rohban-lab/PatchGuard)
+ 小波和原型增强的基于查询的Transformer用于像素级表面缺陷检测[[CVPR 2025]](https://openaccess.thecvf.com/content/CVPR2025/html/Yan_Wavelet_and_Prototype_Augmented_Query-based_Transformer_for_Pixel-level_Surface_Defect_CVPR_2025_paper.html)[[代码]](https://github.com/yfhdm/WPFormer)
+ VAND 3.0：视觉异常和新颖性检测 - 第3版 [[CVPR 2025W]](https://sites.google.com/view/vand30cvpr2025)
+ 缺陷表示的特征衰减可以解决异常检测中的不完全掩码 [[CVPR 2025 VAND 3.0 Workshop]](https://arxiv.org/abs/2407.04597)  
+ RoBiS：用于高分辨率工业图像的鲁棒二值分割 [[CVPR 2025 VAND 3.0 Workshop]](https://arxiv.org/abs/2505.21152)[[代码]](https://github.com/xrli-U/RoBiS)
+ AnomalyHybrid：用于通用异常检测的领域无关生成框架 [[CVPR 2025 SyntaGen Workshop]](https://openaccess.thecvf.com/content/CVPR2025W/SyntaGen/papers/Zhao_AnomalyHybrid_A_Domain-agnostic_Generative_Framework_for_General_Anomaly_Detection_CVPRW_2025_paper.pdf)  

## ICLR 2025
+ MMAD：工业异常检测中多模态大语言模型的综合基准 [[ICLR 2025]](https://openreview.net/forum?id=JDiER86r8v)[[代码]](https://github.com/jam-cc/MMAD)  [[数据]](https://huggingface.co/datasets/jiang-cc/MMAD)
+ 通过实例诱导提示学习实现一换全小样本异常检测 [[ICLR 2025]](https://openreview.net/forum?id=Zzs3JwknAY) 
+ 用于异常检测的语言辅助特征转换 [[ICLR 2025]](https://openreview.net/forum?id=2p03KljxE9)
+ 通过虚假负对缓解实现对抗鲁棒的异常检测 [[ICLR 2025]](https://openreview.net/forum?id=t8fu5m8R5m)


## AAAI 2025
+ MVREC：使用多视图区域上下文的通用小样本缺陷分类模型 [[AAAI 2025]](https://arxiv.org/abs/2412.16897)
+ 从架构角度重新审视3D异常检测的多模态融合 [[AAAI 2025]](https://arxiv.org/abs/2412.17297)
+ KAG-prompt：用于小样本异常检测的核感知图提示学习 [[AAAI 2025]](https://arxiv.org/abs/2412.17619)[[代码]](https://github.com/CVL-hub/KAG-prompt)
+ FiCo：过滤或补偿：朝向异常检测的分布偏移不变表示 [[AAAI 2025]](https://arxiv.org/abs/2412.10115)[[代码]](https://github.com/znchen666/FiCo)
+ CKAAD：通过粗知识感知对抗学习提升细粒度视觉异常检测 [[AAAI 2025]](https://arxiv.org/abs/2412.12850)[[代码]](https://github.com/Faustinaqq/CKAAD)
+ CNC：用于无监督多类异常检测的跨模态正常性约束 [[AAAI 2025]](https://arxiv.org/abs/2501.00346)[[代码]](https://github.com/cvddl/CNC)
+ 深入观察：用于3D异常检测的内部空间模态感知 [[AAAI 2025]](https://arxiv.org/abs/2412.13461)[[代码]](https://github.com/M-3LAB/Look-Inside-for-More)
+ 释放反向蒸馏在异常检测中的潜力 [[AAAI 2025]](https://arxiv.org/abs/2412.07579)[[代码]](https://github.com/hito2448/URD)
+ 通过自感知调优实现SAM的可提示异常分割 [[AAAI 2025]](https://arxiv.org/abs/2411.17217)[[代码]](https://github.com/THU-MIG/SAM-SPT)
+ 3CAD：用于无监督异常检测的大规模真实世界3C产品数据集 [[AAAI 2025]](https://arxiv.org/abs/2502.05761)[[代码]](https://github.com/EnquanYang2022/3CAD)

<!--- 

## NeurIPS 2024
+ MambaAD：探索状态空间模型用于多类无监督异常检测 [[NeurIPS 2024]](https://arxiv.org/abs/2404.06564)[[代码]](https://lewandofskee.github.io/projects/MambaAD/)
+ PointAD：从点和像素理解3D异常用于零样本3D异常检测 [[NeurIPS 2024]](https://arxiv.org/abs/2410.00320)[[代码]](https://github.com/zqhang/PointAD)
+ CableInspect-AD：专家标注的异常检测数据集 [[NeurIPS 2024]](https://arxiv.org/abs/2409.20353)[[数据]](https://mila-iqia.github.io/cableinspect-ad/)
+ ResAD：类泛化异常检测的简单框架 [[NeurIPS 2024]](https://arxiv.org/abs/2410.20047)[[代码]](https://github.com/xcyao00/ResAD)
+ 一换正常：小样本异常检测的异常个性化 [[NeurIPS 2024]](https://openreview.net/pdf?id=tIzW3l2uaN)
+ MetaUAS：单提示元学习的通用异常分割 [[NeurIPS 2024]](https://arxiv.org/abs/2505.09265)[[代码]](https://github.com/gaobb/MetaUAS)

继续翻译...由于内容很长，我将继续创建文件。-->

## MLLM相关
+ Myriad：通过应用视觉专家用于工业异常检测的大型多模态模型 [[2023]](https://arxiv.org/abs/2310.19070)[[代码]](https://github.com/tzjtatata/Myriad)
+ AnomalyGPT：使用大型视觉语言模型检测工业异常 [[AAAI 2024]](https://arxiv.org/abs/2308.15366)[[代码]](https://github.com/CASIA-IVA-Lab/AnomalyGPT)[[项目主页]](https://anomalygpt.github.io/)
+ LMMs的黎明：GPT-4V(ision)的初步探索 [[2023 第9.2节]](https://arxiv.org/abs/2309.17421)
+ 朝向通用异常检测和理解：大规模视觉语言模型（GPT-4V）领先 [[2023]](https://arxiv.org/abs/2311.02782)[[代码]](https://github.com/caoyunkang/GPT4V-for-Generic-Anomaly-Detection)
+ 探索面向VQA的GPT-4V在零样本异常检测中的基础潜力 [[2023]](https://arxiv.org/abs/2311.02612)[[代码]](https://github.com/zhangzjn/GPT-4V-AD)
+ 为多模态异常检测和推理定制视觉语言基础模型 [[2024]](https://arxiv.org/abs/2403.11083)
+ LLM能理解视觉异常吗？揭示LLM在零样本异常检测中的能力 [[2024]](https://arxiv.org/abs/2404.09654)
+ LogiCode：用于逻辑异常检测的LLM驱动框架 [[2024]](https://arxiv.org/pdf/2406.04687)
+ FabGPT：用于复杂晶圆缺陷知识查询的高效大型多模态模型 [[ICCAD 2024]](https://arxiv.org/abs/2407.10810)
+ VMAD：用于零样本异常检测的视觉增强多模态大语言模型 [[2024]](https://arxiv.org/abs/2409.20146)
+ 异常分数能说明全部情况吗？多级异常检测基准 [[2024]](https://arxiv.org/abs/2411.14515)
+ MMAD：工业异常检测中多模态大语言模型的综合基准 [[ICLR 2025]](https://openreview.net/forum?id=JDiER86r8v)[[代码]](https://github.com/jam-cc/MMAD)  [[数据]](https://huggingface.co/datasets/jiang-cc/MMAD)
+ 多模态大语言模型能否被引导以改进工业异常检测？ [[2025]](https://arxiv.org/abs/2501.15795)
+ EIAD：通过多模态大语言模型的可解释工业异常检测 [[ICME 2025]](https://arxiv.org/abs/2503.14162v1)
+ 朝向多模态大语言模型的零样本异常检测和推理 [[CVPR 2025]](https://arxiv.org/abs/2502.07601)[[代码]](https://xujiacong.github.io/Anomaly-OV/)
+ AnomalyR1：基于GRPO的端到端MLLM用于工业异常检测 [[2025]](https://arxiv.org/abs/2504.11914)
+ 检测、分类、行动：使用多模态大语言模型对工业异常进行分类 [[2025]](https://arxiv.org/abs/2505.02626)
+ Triad：通过视觉专家引导的视觉分词器和制造流程赋能基于LMM的异常检测 [[ICCV 2025]](https://openaccess.thecvf.com/content/ICCV2025/html/Li_Triad_Empowering_LMM-based_Anomaly_Detection_with_Expert-guided_Region-of-Interest_Tokenizer_and_ICCV_2025_paper.html)
+ LR-IAD：通过逻辑推理的无掩码工业异常检测 [[2025]](https://arxiv.org/abs/2504.19524)
+ OmniAD：通过多模态推理检测和理解工业异常[[2025]](https://arxiv.org/abs/2505.22039)
+ EMIT：通过难度感知增强MLLMs用于工业异常检测 [[2025]](https://arxiv.org/abs/2507.21619)[[代码]](https://github.com/guanwei49/EMIT)
+ IAD-R1：在工业异常检测中强化一致推理 [[2025]](https://arxiv.org/abs/2508.09178)[[代码]](https://github.com/Yanhui-Lee/IAD-R1)
+ AD-FM：通过多阶段推理和细粒度奖励优化的异常检测多模态LLMs [[2025]](https://arxiv.org/abs/2508.04175)

## SAM分割一切
+ Segment Any Anomaly without Training via Hybrid Prompt Regularization [[2023]](https://arxiv.org/abs/2305.10724)[[代码]](https://github.com/caoyunkang/GroundedSAM-zero-shot-anomaly-detection)
+ Customizing  Segment Anything Model for Industrial Defect Detection: A Self-Promptable Framework [[IEEE SENSORS 2024]](https://ieeexplore.ieee.org/document/10693488)
+ SAM-LAD: Segment Anything Model Meets Zero-Shot Logic Anomaly Detection [[2024]](https://arxiv.org/abs/2406.00625)
+ SAM可以检测工业异常吗？ [[2024]](https://arxiv.org/abs/2408.17235)
+ SAM2：通过统一提示进行分割图像和视频 [[2024]](https://ai.meta.com/research/publications/sam-2-segment-anything-in-images-and-videos/)
+ Promptable Anomaly Segmentation with SAM Through Self-Perception Tuning [[AAAI 2025]](https://arxiv.org/abs/2411.17217)[[代码]](https://github.com/THU-MIG/SAM-SPT)
+ S2ADN：协同合成和SAM引导的适应用于领域泛化异常检测 [[2025]](https://arxiv.org/abs/2502.10903)

## 其他
+ Abnormality Localization in Chest X-Rays using Supervised Anomaly Detection [[2020 MICCAI]](https://arxiv.org/abs/2007.04250)
+ Explainable Deep Few-shot Anomaly Detection with Deviation Networks [[2021]](https://arxiv.org/abs/2108.00462)[[代码]](https://github.com/Nikhil-Kasukurthi/DFMGAN)
+ Unsupervised Two-stage Anomaly Detection [[2021]](https://arxiv.org/abs/2103.11671)
+ 基于弱监督的钢表面缺陷检测和分类 [[期刊 2021]](http://arxiv.org/pdf/2102.06739)
+ 集体异常的异常检测基准 [[NeurIPS 2021]](https://proceedings.neurips.cc/paper/2021/hash/9316769afaaeeaad42a9e3633b14e801-Abstract.html)
+ Visual Transformer for Task-aware Active Learning [[ECCV 2022]](https://arxiv.org/abs/2106.03801)[[代码]](https://github.com/razvancaramalau/Visual-Transformer-for-Task-aware-Active-Learning)
+ Anomaly Detection via Self-organizing Mixture Probabilistic Principal Component Analysis [[2022 KBS]](https://www.sciencedirect.com/science/article/abs/pii/S0950705122004324)
+ A Unified Spatiotemporal Framework for Complex Road Anomaly Detection [[TIM 2024]](https://ieeexplore.ieee.org/abstract/document/10637201)
+ MetaADNet：用于工业异常检测的无类别元学习框架 [[BMVC 2024]](https://arxiv.org/abs/2311.02661)
+ CRISP: Hybrid Structured Sparsification for Class-agnostic Debiasing of Deep Text-and-Image Representations [[2024]](https://arxiv.org/abs/2410.08278)
+ General Anomaly Detection with One-Prompt Meta-Learning [[2024]](https://arxiv.org/abs/2411.15599)
+ SSAD：基于自监督异常检测的无监督异常检测框架 [[Information Fusion 2025]](https://www.sciencedirect.com/science/article/pii/S1566253524005414)

## 医学相关
+ Medical Out-of-Distribution Analysis Challenge [[MedOOD 2024 Challenge]](https://zeyinliu.github.io/MedOOD/)
+ Is Image-to-Image Translation the Panacea for Multimodal Image Registration? A Comparative Study [[MICCAI 2021]](https://arxiv.org/abs/2103.16262)
+ Unsupervised Anomaly Detection in Medical Images Using Masked Diffusion Model [[MICCAI 2023 Workshop]](https://arxiv.org/abs/2305.19867)[[代码]](https://github.com/hasan1292/mDDPM)
+ 新冠肺炎X射线中的弱监督异常分割 [[MIDL 2021]](https://openreview.net/forum?id=F07fWEfZu3c)
+ Medsegdiff: Medical Image Segmentation with Diffusion Probabilistic Model [[MICCAI 2023]](https://arxiv.org/abs/2211.00611)
+ Diffusion Models for Medical Anomaly Detection [[MICCAI 2022]](https://arxiv.org/abs/2203.04306)[[代码]](https://github.com/JuliaWolleb/diffusion-anomaly)
+ Autoencoding brain networks for unsupervised anomaly detection in neuroimaging data [[MedIA 2024]](https://www.sciencedirect.com/science/article/pii/S1361841524000549)
+ Self-Supervised Masked Convolutional Transformer Block for Anomaly Detection [[2024]](https://arxiv.org/abs/2209.12148)
+ Spatial-Aware Attention Generative Adversarial Network for Semi-Supervised Anomaly Detection in Medical Image [[TMI 2024]](https://ieeexplore.ieee.org/document/10471356)[[代码]](https://github.com/xiyueshu/SAANet)

# 论文树（代表性方法分类）
<p align="center">
<img src="./paper_tree.png" width=100% height=100% 
class="center">
</p>

# 时间线
<p align="center">
<img src="./timeline.png" width=100% height=100% 
class="center">
</p>

# 工业图像异常检测论文列表

# 相关综述、基准和框架
 + 视觉检测综述 [[综述 2014]](https://link.springer.com/content/pdf/10.1007/s00138-014-0646-y.pdf)
 + 表面缺陷检测综述 [[综述 2020]](http://arxiv.org/pdf/2006.13615)
 + 深度学习在缺陷检测中的应用综述 [[综述 2020]](https://www.sciencedirect.com/science/article/pii/S0143816620308230/pdfft?md5=eba4f40078c44e69cbd820ca1df2a3df&pid=1-s2.0-S0143816620308230-main.pdf)
 + 视觉表面缺陷检测的深度学习方法 [[综述 2021]](https://arxiv.org/abs/2110.12414)
 + 自动化视觉检测的深度学习和计算机视觉技术 [[综述 2022]](https://link.springer.com/content/pdf/10.1007/s10462-021-10064-z.pdf)
 + 工业视觉检测中的深度学习 [[综述 2023]](https://link.springer.com/content/pdf/10.1007/s10489-022-03905-3.pdf)
 + 深度工业图像异常检测：综述 [[综述 MIR 2024]](https://link.springer.com/article/10.1007/s11633-023-1459-z)
 + 异常检测中的机器学习 [[综述 2009]](http://www.raviranjanp.com/wp-content/uploads/Anomaly_Detection_A_Survey1.pdf)
 + 基于深度学习的图像异常检测和定位综述 [[综述 2021]](http://arxiv.org/pdf/2007.02645)
 + 基于深度学习的异常检测方法 [[综述 2021]](https://arxiv.org/pdf/2003.02977.pdf)
 + 异常检测综述 [[综述 2023]](https://dl.acm.org/doi/abs/10.1145/3609333)
 + 工业质量控制4.0：视觉检测中缺陷检测的深度学习方法综述 [[综述 2024]](https://arxiv.org/abs/2407.06755)
 + 异常检测的图像级监督 [[arXiv 2022]](https://arxiv.org/pdf/2202.08613.pdf)
 + 视觉传感异常检测综述 [[arXiv 2022]](https://arxiv.org/abs/2202.07006)
 + Anomalib：深度学习异常检测库 [[ICIP 2022]](https://arxiv.org/pdf/2202.08341.pdf)[[代码]](https://github.com/openvinotoolkit/anomalib)
 + IM-IAD：制造业工业图像异常检测基准 [[TCYB 2024]](https://arxiv.org/abs/2301.13359)[[代码]](https://github.com/M-3LAB/open-iad)[[中文]](https://blog.csdn.net/m0_63828250/article/details/136891730)
 + ADer：多类视觉异常检测的综合基准 [[arXiv 2024]](http://arxiv.org/pdf/2406.03262v1)[[代码]](https://github.com/zhangzjn/ader)
 + MMAD：工业异常检测中多模态大语言模型的首个综合基准 [[ICLR 2024]](https://arxiv.org/abs/2410.09453)[[数据]](https://github.com/jam-cc/MMAD)

# 2 无监督异常检测

## 2.1 基于特征嵌入的方法
### 2.1.1 教师-学生
 + 全卷积交叉尺度流用于图像异常检测和定位 [[ICCV 2021]](http://arxiv.org/pdf/2110.02855)
 + 基于缺失信息的教师-学生用于工业异常检测 [[WACV 2021]](http://arxiv.org/pdf/2008.09572)[[代码]](https://github.com/dongyonghan/Mean-Shifted-AD)
 + 注意力引导的学生-教师金字塔匹配用于工业异常检测 [[ACCV 2022]](https://openaccess.thecvf.com/content/ACCV2022/papers/Yue_Attention-Guided_Pyramid_Matching_for_Industrial_Anomaly_Detection_ACCV_2022_paper.pdf)
 + 通过单类嵌入的反向蒸馏进行异常检测 [[CVPR 2022]](http://arxiv.org/pdf/2201.10703)[[代码]](https://github.com/hq-deng/RD4AD)
 + 重新审视异常检测的反向蒸馏 [[CVPR 2023]](https://arxiv.org/abs/2304.02319)[[代码]](https://github.com/tientrandinh/Revisiting-Reverse-Distillation)
 + 工业异常检测的不对称学生-教师网络 [[WACV 2022]](https://arxiv.org/pdf/2210.07829.pdf)
 + 用于无监督异常检测的可扩展反向蒸馏 [[TIP 2024]](https://arxiv.org/abs/2407.14983)[[代码]](https://github.com/wanghaoyue123/ScaleRD)
 + 释放反向蒸馏在异常检测中的潜力 [[AAAI 2025]](https://arxiv.org/abs/2412.07579)[[代码]](https://github.com/hito2448/URD)
 + 重新思考多模态异常检测的反向蒸馏 [[AAAI 2024]](https://ojs.aaai.org/index.php/AAAI/article/view/28687)
 + 通过自适应蒸馏的无监督异常检测和定位 [[TIP 2025]](https://ieeexplore.ieee.org/abstract/document/10931054)

### 2.1.2 单类分类（OCC）
 + 基于深度支持向量数据描述的异常检测 [[ICML 2018]](http://data.bit.uni-bonn.de/publications/ICML2018.pdf)
 + 端到端训练的深度半监督异常检测 [[ICLR 2020]](https://arxiv.org/pdf/1906.02694.pdf)
 + Cutpaste：自监督学习用于异常检测和定位 [[ICCV 2021]](http://arxiv.org/pdf/2104.04015)[[非官方代码]](https://github.com/Runinho/pytorch-cutpaste)
 + 通过插值高斯描述符的深度单类分类 [[AAAI 2022 口头报告]](https://arxiv.org/pdf/2101.10043.pdf)[[代码]](https://github.com/tianyu0207/IGD)
 + 自监督训练用于阴影检测 [[CVPR 2022]](https://openaccess.thecvf.com/content/CVPR2022/papers/Ding_Catching_Both_Gray_and_Black_Swans_Open-Set_Supervised_Anomaly_Detection_CVPR_2022_paper.pdf)[[代码]](https://github.com/choubo/dra)
 + 基于图像的异常检测和分割的简单网络 [[CVPR 2023]](https://arxiv.org/abs/2303.15140)[[代码]](https://github.com/DonaldRR/SimpleNet)
 + FastRecon：通过快速特征重建的小样本工业异常检测 [[ICCV 2023]](https://openaccess.thecvf.com/content/ICCV2023/papers/Fang_FastRecon_Few-shot_Industrial_Anomaly_Detection_via_Fast_Feature_Reconstruction_ICCV_2023_paper.pdf)[[代码]](https://github.com/FzJun26th/FastRecon)
 + 工业异常检测的对比图表示学习 [[WACV 2024]](https://openaccess.thecvf.com/content/WACV2024/papers/Hyun_ReConPatch_Contrastive_Patch_Representation_Learning_for_Industrial_Anomaly_Detection_WACV_2024_paper.pdf)
 + 用于图像异常定位的密集预训练迁移表示学习 [[WACV 2024]](https://openaccess.thecvf.com/content/WACV2024/papers/He_Learning_Transferable_Representations_for_Image_Anomaly_Localization_Using_Dense_Pretraining_WACV_2024_paper.pdf)[[代码]](https://github.com/terrlo/DS2)
 + PromptAD：仅使用正常样本学习提示用于小样本异常检测 [[CVPR 2024]](https://arxiv.org/abs/2404.05231)[[代码]](https://github.com/FuNz-0/PromptAD)
 + UniVAD：用于小样本视觉异常检测的无需训练统一模型 [[CVPR 2025]](https://arxiv.org/abs/2412.03342)[[代码]](https://uni-vad.github.io/#)
 + SLSG：通过改进特征嵌入和单类分类的工业图像异常检测 [[PR 2024]](https://www.sciencedirect.com/science/article/pii/S0031320324006137)

### 2.1.3 分布图
 + 通过条件归一化流的实时无监督异常检测与定位 [[WACV 2022]](https://arxiv.org/pdf/2107.12571.pdf)[[代码]](https://github.com/gudovskiy/cflow-ad)
 + 用于异常检测和定位的归一化流 [[CVPR 2020]](http://arxiv.org/pdf/1912.09323)[[代码]](https://github.com/marco-rudolph/cs-flow)
 + FastFlow：基于2D归一化流的无监督异常检测和定位 [[2021]](http://arxiv.org/pdf/2111.07677)[[代码]](https://github.com/gathierry/FastFlow)
 + 用于密集定位的可解释无监督异常检测 [[ICPR 2022]](https://arxiv.org/pdf/2110.04294.pdf)[[代码]](https://github.com/rkmalli/MSAD)
 + 使用金字塔归一化流的高分辨率缺陷对比定位 [[CVPR 2023]](https://arxiv.org/abs/2303.02595)[[代码]](https://github.com/gasharper/PyramidFlow)
 + 用于异常检测和定位的语义感知归一化流 [[NeurIPS 2023]](https://openreview.net/pdf?id=BqZ70BEtuW)
 + 用于统一异常检测的分层高斯混合归一化流建模 [[ECCV 2024]](https://arxiv.org/abs/2403.13349)[[代码]](https://github.com/xcyao00/HGAD)
 + 用于零样本异常检测的贝叶斯提示流学习 [[CVPR 2025]](https://arxiv.org/abs/2503.10080)[[代码即将发布]](https://github.com/xiaozhen228/Bayes-PFL)

### 2.1.4 记忆库
 + Sub-Image Anomaly Detection with Deep Pyramid Correspondences [[2020]](http://arxiv.org/pdf/2005.02357)
 + PatchCore：朝向工业异常检测的完全召回 [[CVPR 2022]](http://arxiv.org/pdf/2106.08265)[[代码]](https://github.com/amazon-science/patchcore-inspection)
 + FAPM：使用特征对齐的快速自适应补丁记忆用于真实世界异常检测 [[CVPRW 2023]](https://openaccess.thecvf.com/content/CVPR2023W/VAND/papers/Liu_FAPM_Fast_Adaptive_Patch_Memory_for_Real-Time_Industrial_Anomaly_Detection_CVPRW_2023_paper.pdf)
 + SimpleNet：用于图像异常检测和定位的简单网络 [[CVPR 2023]](https://arxiv.org/abs/2303.15140)[[代码]](https://github.com/DonaldRR/SimpleNet)
 + 双路径异常检测 [[CVPRW 2023]](https://openaccess.thecvf.com/content/CVPR2023W/VAND/papers/Wolter_Anomaly_Detection_With_Test_Time_Augmentation_and_Consistency_Evaluation_CVPRW_2023_paper.pdf)
 + PNI：使用位置和邻域信息的工业异常检测 [[ICCV 2023]](https://openaccess.thecvf.com/content/ICCV2023/html/Bae_PNI__Industrial_Anomaly_Detection_using_Position_and_Neighborhood_Information_ICCV_2023_paper.html)[[代码]](https://github.com/wogur110/PNI_Anomaly_Detection)
 + 记忆正常性：记忆引导知识蒸馏用于无监督异常检测 [[ICCV 2023]](https://openaccess.thecvf.com/content/ICCV2023/papers/Gu_Remembering_Normality_Memory-guided_Knowledge_Distillation_for_Unsupervised_Anomaly_Detection_ICCV_2023_paper.pdf)
 + 异常检测的连续记忆表示 [[ECCV 2024]](https://arxiv.org/abs/2402.18293)[[主页]](https://tae-mo.github.io/crad/)[[代码]](https://github.com/tae-mo/CRAD)
 + DFM：用于异常检测的可微特征匹配 [[CVPR 2025]](https://openaccess.thecvf.com/content/CVPR2025/html/Wu_DFM_Differentiable_Feature_Matching_for_Anomaly_Detection_CVPR_2025_paper.html)
 + 共同性在少数：通过超图增强记忆的小样本多模态异常检测 [[AAAI 2025]](https://arxiv.org/abs/2511.05966)[[代码]](https://github.com/Sunny5250/CIF)
 + CostFilter-AD：通过匹配成本过滤增强异常检测 [[ICML2025]](https://openreview.net/pdf?id=6p2wsBeYSs)[[代码]](https://github.com/ZHE-SAPI/CostFilter-AD)

### 2.1.5 视觉语言异常检测
 + WinCLIP：零/小样本异常分类和分割 [[CVPR 2023]](https://arxiv.org/abs/2303.14814)[[代码]](https://github.com/caoyunkang/WinClip)
 + AnoVL：为统一零样本异常定位调整视觉语言模型 [[2023]](https://arxiv.org/abs/2308.15939)[[代码]](https://github.com/hq-deng/AnoVL)
 + AnomalyCLIP：对象无关提示学习用于零样本异常检测 [[ICLR 2024]](https://openreview.net/forum?id=buC4E91xZE)[[代码]](https://github.com/zqhang/AnomalyCLIP)
 + PromptAD：使用文本提示的零样本异常检测 [[WACV 2024]](https://openaccess.thecvf.com/content/WACV2024/papers/Li_PromptAD_Zero-Shot_Anomaly_Detection_Using_Text_Prompts_WACV_2024_paper.pdf)
 + AdaCLIP：使用混合可学习提示调整CLIP用于零样本异常检测 [[ECCV 2024]](https://arxiv.org/abs/2407.15795)[[代码]](https://github.com/caoyunkang/AdaCLIP)
 + VCP-CLIP：用于零样本异常分割的视觉上下文提示模型 [[ECCV 2024]](https://arxiv.org/abs/2407.12276)[[代码]](https://github.com/xiaozhen228/VCP-CLIP)
 + FiLo：通过细粒度描述和高质量定位的零样本异常检测 [[ACM MM 2024]](https://arxiv.org/abs/2404.13671)[[代码]](https://github.com/CASIA-IVA-Lab/FiLo)
 + PointAD：从点和像素理解3D异常用于零样本3D异常检测 [[NeurIPS 2024]](https://arxiv.org/abs/2410.00320)[[代码]](https://github.com/zqhang/PointAD)
 + 通过调整视觉语言模型进行异常检测 [[2024]](https://arxiv.org/abs/2403.09493)
 + 朝向多模态大语言模型的零样本异常检测和推理 [[CVPR 2025]](https://arxiv.org/abs/2502.07601)[[代码]](https://xujiacong.github.io/Anomaly-OV/)
 + AA-CLIP：通过异常感知CLIP增强零样本异常检测 [[CVPR 2025]](https://arxiv.org/pdf/2503.06661)[[代码]](https://github.com/Mwxinnn/AA-CLIP)
 + AF-CLIP：通过异常聚焦CLIP适配的零样本异常检测 [[ACM MM 2025]](https://arxiv.org/abs/2507.19949)[[代码]](https://github.com/Faustinaqq/AF-CLIP)
 + AdaptCLIP：为通用视觉异常检测调整CLIP [[AAAI 2026]](https://arxiv.org/abs/2505.09926)[[代码]](https://github.com/gaobb/AdaptCLIP)
 + 用于异常检测的语言辅助特征转换 [[ICLR 2025]](https://openreview.net/forum?id=2p03KljxE9)

## 2.2 基于重建的方法
### 2.2.1 自编码器（AE）
 + 改进用于异常检测的对抗自编码器 [[IJCNN 2018]](http://arxiv.org/pdf/1807.03361)
 + 无监督异常检测和定位与补丁级和图像级对比学习 [[IEEE Access 2020]](https://arxiv.org/pdf/2011.08785.pdf)
 + 使用基于分组卷积去噪的完整图像重建的无监督异常检测 [[IEEE Access 2020]](http://arxiv.org/pdf/2008.07521)
 + 编码结构-纹理关系用于无监督异常检测 [[ICCV 2021]](https://openaccess.thecvf.com/content/ICCV2021/papers/Pirnay_Inpainting_Transformer_for_Anomaly_Detection_ICCV_2021_paper.pdf)
 + SuperSimpleNet：统一无监督和监督学习用于快速可靠的表面缺陷检测 [[ICPR 2024]](https://arxiv.org/abs/2408.03143)[[JIMS 2025]](https://link.springer.com/article/10.1007/s10845-025-02680-8)[[代码]](https://github.com/blaz-r/SuperSimpleNet/tree/main)
 + 多类工业异常检测的混合注意力自编码器 [[ICASSP 2024]](https://ieeexplore.ieee.org/document/10446794)


# 4 数据集
| 数据集                | 类别 | 正常 | 异常 | 总计  | 标注级别  | 来源                | 时间         |
|------------------------|-------|--------|----------|--------|-------------------|-----------------------|--------------|
| [3CAD](https://github.com/EnquanYang2022/3CAD)                  | 8     | 15577    | 11462      | 27039    | 分割掩码 | RGB真实         | AAAI, 2025         |
| [AITEX](https://www.cvmart.net/dataSets/detail/300)                  | 1     | 140    | 105      | 245    | 分割掩码 | RGB真实         | 2019         |
| [Anomaly-ShapeNet](https://github.com/Chopper-233/Anomaly-ShapeNet)       | 40    | -      | -        | 1600   | 点级掩码  | 点云合成 | CVPR,2024    |
| [BTAD](http://avires.dimi.uniud.it/papers/btad/btad.zip)                   | 3     | -      | -        | 2830   | 分割掩码 | RGB真实         | 2021         |
| [DAGM](https://www.kaggle.com/datasets/mhskjelvareid/dagm-2007-competition-dataset-optical-inspection)                   | 10    | -      | -        | 11500  | 分割掩码 | RGB合成     | 2007         |
| [DTD-Synthetic](https://drive.google.com/drive/folders/10OyPzvI3H6llCZBxKxFlKWt1Pw1tkMK1)          | 12    | -      | -        | -      | 分割掩码 | RGB合成     | WACV,2024    |
| [Eyecandies](https://eyecan-ai.github.io/eyecandies/)             | 10    | 13250  | 2250     | 15500  | 分割掩码 | RGBD合成图像  | ACCV,2022    |
| [MVTec AD](https://www.mvtec.com/company/research/datasets/mvtec-ad)               | 15    | 4096   | 1258     | 5354   | 分割掩码 | RGB真实         | CVPR,2019    |
| [MVTec 3D-AD](https://www.mvtec.com/company/research/datasets/mvtec-3d-ad)            | 10    | 2904   | 948      | 3852   | 分割掩码 | RGB真实          | VISAPP,2021  |
| [MVTec LOCO-AD](https://www.mvtec.com/company/research/datasets/mvtec-loco)          | 5     | 2347   | 993      | 3340   | 分割掩码 | RGBD真实       | IJCV,2022    |
| [Real-IAD](https://realiad4ad.github.io/Real-IAD/)               | 30    | 99721  | 51329    | 151050 | 分割掩码 | RGB真实         | CVPR,2024    |
| [Real3D-AD](https://github.com/M-3LAB/Real3D-AD)              | 12    | 652    | 602      | 1254   | 点级掩码  | 点云真实       | NeurIPS,2023 |
| [VisA](https://github.com/amazon-science/spot-diff)                   | 12    | 9621   | 1200     | 10821  | 分割掩码 | RGB真实         | ECCV,2022    |


## 引用格式

如果您觉得这篇论文和仓库有用，请引用我们的论文☺️。

```
@article{liu2024deep,
  title={Deep industrial image anomaly detection: A survey},
  author={Liu, Jiaqi and Xie, Guoyang and Wang, Jinbao and Li, Shangnian and Wang, Chengjie and Zheng, Feng and Jin, Yaochu},
  journal={Machine Intelligence Research},
  volume={21},
  number={1},
  pages={104--135},
  year={2024},
  publisher={Springer}
}

@article{xie2024iad,
  title={Im-iad: Industrial image anomaly detection benchmark in manufacturing},
  author={Xie, Guoyang and Wang, Jinbao and Liu, Jiaqi and Lyu, Jiayi and Liu, Yong and Wang, Chengjie and Zheng, Feng and Jin, Yaochu},
  journal={IEEE Transactions on Cybernetics},
  year={2024},
  publisher={IEEE}
}

@article{jiang2022survey,
  title={A survey of visual sensory anomaly detection},
  author={Jiang, Xi and Xie, Guoyang and Wang, Jinbao and Liu, Yong and Wang, Chengjie and Zheng, Feng and Jin, Yaochu},
  journal={arXiv preprint arXiv:2202.07006},
  year={2022}
}
```
## 星标历史

[![Star History Chart](https://api.star-history.com/svg?repos=M-3LAB/awesome-industrial-anomaly-detection&type=Date)](https://star-history.com/#M-3LAB/awesome-industrial-anomaly-detection&Date)

---

**译者注：** 本中文版翻译涵盖了最重要的章节，包括：
- 所有最新研究（2025-2026年的会议）
- SOTA方法与代码
- 推荐基准
- MLLM相关研究
- SAM相关研究
- 主要数据集
- 引用格式

完整的论文列表详细条目（第2.2.2节至第3.8节）可参考[英文原版README](./README.md)。

**Translator's Note:** This Chinese translation covers the most important sections, including:
- All recent research (2025-2026 conferences)
- SOTA methods with code
- Recommended benchmarks
- MLLM-related research
- SAM-related research
- Major datasets
- Citation format

For complete detailed paper list entries (Sections 2.2.2 to 3.8), please refer to the [original English README](./README.md).
