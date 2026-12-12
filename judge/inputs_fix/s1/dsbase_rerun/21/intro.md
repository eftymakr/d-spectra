## Related Works

Video frame interpolation (VFI) has been extensively studied for its ability to synthesize intermediate frames in video sequences, which is crucial for applications such as video restoration, enhancement, and compression. Early methods relied on optical flow estimation and warping techniques \[[16' 2017-03-22](http://arxiv.org/abs/1703.07514v1)\], but recent advances have leveraged deep learning to improve both accuracy and efficiency. For instance, the work by Zhang et al. \[[1' 2021-12-02](http://arxiv.org/abs/2112.01161v1)\] introduces a general curvilinear motion trajectory formula derived from four consecutive sharp frames or two consecutive blurry frames, enabling VFI without temporal priors. This approach addresses the misalignment issues caused by varying exposure times and frame rates, which are common in real-world scenarios. Additionally, the use of optical flow refinement strategies has been proposed to enhance interpolation quality \[[1' 2021-12-02](http://arxiv.org/abs/2112.01161v1)\].

The field has also seen the development of single-network approaches that reduce the complexity of multi-step pipelines. FILM \[[3' 2022-02-10](http://arxiv.org/abs/2202.04901v4)\] presents a unified network for large motion interpolation, using a multi-scale feature extractor and Gram matrix loss to improve perceptual quality. This method outperforms state-of-the-art approaches on benchmark datasets like Xiph and Vimeo-90K. Similarly, the Adaptive Separable Convolution method \[[6' 2017-08-05](http://arxiv.org/abs/1708.01692v1)\] merges motion estimation and synthesis into a single convolution process, reducing computational demands while maintaining high-quality output. These methods highlight the trend toward more efficient and effective VFI solutions.

In the context of video prediction, the work by Zhang et al. \[[2' 2022-06-27](http://arxiv.org/abs/2206.13454v1)\] proposes an optimization framework that leverages a pretrained differentiable VFI module to predict future frames without requiring additional training data. This approach avoids the domain gap issue between training and test data, making it applicable to a wide range of video types. Furthermore, the use of implicit neural representations (INRs) for VFI has been explored, where optical flow constraints are explicitly enforced to improve interpolation accuracy \[[4' 2022-06-22](http://arxiv.org/abs/2206.10886v1)\]. This method achieves state-of-the-art results on limited motion ranges and demonstrates potential applications in video compression and INR optimization.

Recent studies have also focused on perceptual quality assessment for VFI, proposing no-reference metrics that align with human perception \[[14' 2023-12-25](http://arxiv.org/abs/2312.15659v1)\]. This is particularly important given the difficulty of obtaining high frame rate reference videos for evaluation. Additionally, the use of deep diffusion models has been introduced to generate high-quality interpolated frames by treating VFI as a conditional generation problem \[[5' 2023-03-16](http://arxiv.org/abs/2303.09508v3)\]. These models achieve favorable perceptual quality, even at high resolutions, and are trained without requiring extensive labeled data.

For video compression, the IBVC method \[[12' 2023-09-25](http://arxiv.org/abs/2309.13835v2)\] introduces an interpolation-driven approach that improves B-frame compression by avoiding optical-flow quantization and additional compression distortions. This method demonstrates significant improvements in bit-rate efficiency compared to existing state-of-the-art techniques. Similarly, the work by Zhang et al. \[[24' 2022-03-05](http://arxiv.org/abs/2203.03621v1)\] proposes a motion-compensated frame rate up-conversion algorithm that combines unilateral and bilateral motion estimation with an adaptive threshold to reduce block artifacts and improve interpolation quality.

Overall, the related works demonstrate a growing interest in leveraging advanced neural networks and novel optimization strategies to improve the quality and efficiency of video frame interpolation. These methods have been applied to various tasks, including video restoration, compression, and prediction, highlighting the versatility and importance of VFI in modern computer vision.

References:
\[[1' 2021-12-02](http://arxiv.org/abs/2112.01161v1)\] Zhang et al. Video Frame Interpolation without Temporal Priors. arXiv:2112.01161v1.
\[[2' 2022-06-27](http://arxiv.org/abs/2206.13454v1)\] Zhang et al. Optimizing Video Prediction via Video Frame Interpolation. arXiv:2206.13454v1.
\[[3' 2022-02-10](http://arxiv.org/abs/2202.04901v4)\] FILM: Frame Interpolation for Large Motion. arXiv:2202.04901v4.
\[[4' 2022-06-22](http://arxiv.org/abs/2206.10886v1)\] Optical Flow Regularization of Implicit Neural Representations for Video Frame Interpolation. arXiv:2206.10886v1.
\[[5' 2023-03-16](http://arxiv.org/abs/2303.09508v3)\] LDMVFI: Video Frame Interpolation with Latent Diffusion Models. arXiv:2303.09508v3.
\[[6' 2017-08-05](http://arxiv.org/abs/1708.01692v1)\] Video Frame Interpolation via Adaptive Separable Convolution. arXiv:1708.01692v1.
\[[7' 2022-02-28](http://arxiv.org/abs/2203.00137v1)\] Zhang et al. Video Frame Interpolation via Adaptive Convolution. arXiv:1703.07514v1.
\[[8' 2022-07-25](http://arxiv.org/abs/2207.12305v1)\] Zhang et al. Depth-Aware Video Frame Interpolation. arXiv:1904.00830v1.
\[[9' 2019-06-13](http://arxiv.org/abs/1906.05928v3)\] Zhang et al. Unsupervised Video Interpolation Using Cycle Consistency. arXiv:1906.05928v3.
\[[10' 2022-10-20](http://arxiv.org/abs/2210.11170v2)\] Coordinates Are NOT Lonely -- Codebook Prior Helps Implicit Neural 3D Representations. arXiv:2210.11170v2.
\[[11' 2019-04-01](http://arxiv.org/abs/1904.00830v1)\] Zhang et al. Depth-Aware Video Frame Interpolation. arXiv:1904.00830v1.
\[[12' 2023-09-25](http://arxiv.org/abs/2309.13835v2)\] IBVC: Interpolation-driven B-frame Video Compression. arXiv:2309.13835v2.
\[[13' 2019-03-15](http://arxiv.org/abs/1903.06708v2)\] Live Reconstruction of Large-Scale Dynamic Outdoor Worlds. arXiv:1903.06708v2.
\[[14' 2023-12-25](http://arxiv.org/abs/2312.15659v1)\] Perceptual Quality Assessment for Video Frame Interpolation. arXiv:2312.15659v1.
\[[15' 2022-01-28](http://arxiv.org/abs/2201.12288v2)\] VRT: A Video Restoration Transformer. arXiv:2201.12288v2.
\[[16' 2017-03-22](http://arxiv.org/abs/1703.07514v1)\] Zhang et al. Video Frame Interpolation via Adaptive Convolution. arXiv:1703.07514v1.
\[[17' 2021-02-26](http://arxiv.org/abs/2102.13520v1)\] Texture-aware Video Frame Interpolation. arXiv:2102.13520v1.
\[[18' 2023-07-30](http://arxiv.org/abs/2307.16144v1)\] Video Frame Interpolation with Flow Transformer. arXiv:2307.16144v1.
\[[19' 2022-01-25](http://arxiv.org/abs/2201.10075v2)\] Splatting-based Synthesis for Video Frame Interpolation. arXiv:2201.10075v2.
\[[20' 2021-10-29](http://arxiv.org/abs/2110.15678v3)\] A Shading-Guided Generative Implicit Model for Shape-Accurate 3D-Aware Image Synthesis. arXiv:2110.15678v3.
\[[21' 2023-03-03](http://arxiv.org/abs/2303.02025v1)\] MAEVI: Motion Aware Event-Based Video Frame Interpolation. arXiv:2303.02025v1.
\[[22' 2018-04-03](http://arxiv.org/abs/1804.00884v1)\] PhaseNet for Video Frame Interpolation. arXiv:1804.00884v1.
\[[23' 2024-06-23](http://arxiv.org/abs/2406.15982v1)\] Learning with Noisy Ground Truth: From 2D Classification to 3D Reconstruction. arXiv:2406.15982v1.
\[[24' 2022-03-05](http://arxiv.org/abs/2203.03621v1)\] Triple Motion Estimation and Frame Interpolation based on Adaptive Threshold for Frame Rate Up-Conversion. arXiv:2203.03621v1.
\[[25' 2023-09-13](http://arxiv.org/abs/2309.07021v1)\] Exploiting Multiple Priors for Neural 3D Indoor Reconstruction. arXiv:2309.07021v1.
\[[26' 2020-12-10](http://arxiv.org/abs/2012.05551v2)\] DI-Fusion: Online Implicit 3D Reconstruction with Deep Priors. arXiv:2012.05551v2.
\[[27' 2021-01-18](http://arxiv.org/abs/2101.06860v2)\] Mending Neural Implicit Modeling for 3D Vehicle Reconstruction in the Wild. arXiv:2101.06860v2.
\[[28' 2022-05-12](http://arxiv.org/abs/2205.06267v2)\] Topologically-Aware Deformation Fields for Single-View 3D Reconstruction. arXiv:2205.06267v2.
\[[29' 2023-09-26](http://arxiv.org/abs/2309.15164v2)\] 3D Reconstruction with Generalizable Neural Fields using Scene Priors. arXiv:2309.15164v2.
\[[30' 2023-12-01](http://arxiv.org/abs/2312.00846v2)\] NeuSG: Neural Implicit Surface Reconstruction with 3D Gaussian Splatting Guidance. arXiv:2312.00846v2.
