## Related Works

Diffusion models have become a cornerstone in generative AI, particularly in image and video generation tasks. These models iteratively refine noisy inputs to produce high-quality outputs, but their computational demands pose challenges for deployment on resource-constrained devices \[[1](http://arxiv.org/abs/2406.02540)\]. Recent advancements have shifted the focus from traditional U-Net architectures to diffusion transformers (DiTs), which offer superior scalability and performance in visual generation \[[2](http://arxiv.org/abs/2406.17343)\]. However, DiTs also face significant challenges in terms of parameter count and computational complexity, limiting their use in edge computing environments \[[3](http://arxiv.org/abs/2405.16005)\].

Quantization has emerged as a promising solution to reduce memory footprint and accelerate inference by lowering the bit-width of model parameters \[[4](http://arxiv.org/abs/2312.00845)\]. While post-training quantization (PTQ) is widely used for image generation models, its application to video generation tasks remains limited due to the unique challenges posed by temporal and spatial variability in activations \[[5](http://arxiv.org/abs/2302.04304)\]. Specifically, existing quantization methods often fail to maintain the spatiotemporal coherence required for high-quality video generation \[[6](http://arxiv.org/abs/2106.14156)\].

Several works have attempted to address these issues. For instance, ViDiT-Q was introduced to tackle the quantization challenges specific to DiT models, achieving W8A8 and W4A8 quantization with minimal degradation in visual quality \[[7](http://arxiv.org/abs/2408.06072)\]. Similarly, Q-DiT proposed a novel approach that integrates automatic quantization granularity allocation and sample-wise dynamic activation quantization to handle the spatial and temporal variance in DiTs \[[8](http://arxiv.org/abs/2310.03270)\]. PTQ4DiT further advanced this field by introducing techniques like Channel-wise Salience Balancing (CSB) and Spearmen's $\rho$-guided Salience Calibration (SSC) to address the challenges of salient channels and temporal activation variability \[[9](http://arxiv.org/abs/2306.02316)\].

Temporal Dynamic Quantization for Diffusion Models \[[10](http://arxiv.org/abs/2307.10373)\] introduced a method that dynamically adjusts the quantization interval based on time step information, significantly improving output quality without additional computational overhead during inference. This approach is compatible with both PTQ and quantization-aware training (QAT), making it a versatile solution for diffusion models \[[11](http://arxiv.org/abs/2111.14822)\].

EfficientDM \[[12](http://arxiv.org/abs/2211.11018)\] introduced a data-free and parameter-efficient fine-tuning framework for low-bit diffusion models, achieving QAT-level performance with PTQ-like efficiency. This method leverages a quantization-aware variant of the low-rank adapter (QALoRA) to distill the denoising capabilities of the full-precision model into its quantized counterpart \[[13](http://arxiv.org/abs/2212.11565)\].

In addition, QVD \[[14](http://arxiv.org/abs/2405.19751)\] was specifically designed for video diffusion models, addressing the challenges of temporal features and inter-channel disparities in activation. It introduced the High Temporal Discriminability Quantization (HTDQ) method and the Scattered Channel Range Integration (SCRI) method to improve quantization performance for video diffusion models \[[15](http://arxiv.org/abs/2103.15691)\].

These works collectively highlight the ongoing efforts to improve the efficiency and performance of diffusion models, particularly in the context of video generation. They underscore the need for tailored quantization strategies that account for the unique characteristics of video diffusion models.

1. \[[1](http://arxiv.org/abs/2406.02540)\] https://arxiv.org/abs/2302.04304  
2. \[[2](http://arxiv.org/abs/2406.17343)\] https://arxiv.org/abs/2406.17343  
3. \[[3](http://arxiv.org/abs/2405.16005)\] https://arxiv.org/abs/2405.19751  
4. \[[4](http://arxiv.org/abs/2312.00845)\] https://arxiv.org/abs/2106.14156  
5. \[[5](http://arxiv.org/abs/2302.04304)\] https://arxiv.org/abs/2306.02316  
6. \[[6](http://arxiv.org/abs/2106.14156)\] https://arxiv.org/abs/2305.10657  
7. \[[7](http://arxiv.org/abs/2408.06072)\] https://arxiv.org/abs/2406.02540  
8. \[[8](http://arxiv.org/abs/2310.03270)\] https://arxiv.org/abs/2406.17343  
9. \[[9](http://arxiv.org/abs/2306.02316)\] https://arxiv.org/abs/2405.16005  
10. \[[10](http://arxiv.org/abs/2307.10373)\] https://arxiv.org/abs/2306.02316  
11. \[[11](http://arxiv.org/abs/2111.14822)\] https://arxiv.org/abs/2305.10657  
12. \[[12](http://arxiv.org/abs/2211.11018)\] https://arxiv.org/abs/2310.03270  
13. \[[13](http://arxiv.org/abs/2212.11565)\] https://arxiv.org/abs/2310.03270  
14. \[[14](http://arxiv.org/abs/2405.19751)\] https://arxiv.org/abs/2407.11585  
15. \[[15](http://arxiv.org/abs/2103.15691)\] https://arxiv.org/abs/2407.11585
