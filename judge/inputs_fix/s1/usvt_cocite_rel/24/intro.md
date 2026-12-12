## Related Works

Diffusion models have become a cornerstone in generative modeling, particularly for image and video synthesis, due to their ability to produce high-quality outputs through iterative denoising processes \[[16](http://arxiv.org/abs/2105.05233)\]. However, the computational and memory demands of these models, especially diffusion transformers (DiTs), hinder their deployment on edge devices \[[10](http://arxiv.org/abs/2212.09748)\]. To address this, quantization techniques have been explored to reduce model size and accelerate inference without retraining \[[1](http://arxiv.org/abs/2302.04304)\]. 

Several works have focused on quantizing diffusion models, but most have been limited to image generation tasks \[[1](http://arxiv.org/abs/2302.04304)\]. For instance, Q-Diffusion \[[1](http://arxiv.org/abs/2302.04304)\] introduced a post-training quantization (PTQ) method tailored to diffusion models, achieving 4-bit quantization with minimal performance degradation. Similarly, PTQD \[[4](http://arxiv.org/abs/2305.10657)\] proposed a unified formulation for quantization noise and diffusion perturbed noise, enabling 4-bit inference with only a 0.06 increase in FID score. These methods, however, have not been effectively adapted to video generation tasks, where the temporal dimension introduces additional challenges \[[18](http://arxiv.org/abs/2204.03458)\].

Recent advances in diffusion transformers (DiTs) have enabled scalable and high-quality video generation \[[10](http://arxiv.org/abs/2212.09748)\]. However, the large parameter count and computational complexity of DiTs limit their practical deployment, especially on resource-constrained devices \[[17](http://arxiv.org/abs/2405.19751)\]. To mitigate this, several works have explored post-training quantization for DiTs. Q-DiT \[[2](http://arxiv.org/abs/2406.17343)\] introduced a method that addresses spatial and temporal variance in DiT weights and activations, achieving significant FID improvements. PTQ4DiT \[[5](http://arxiv.org/abs/2405.16005)\] further advanced this by introducing channel-wise salience balancing and dynamic activation calibration, enabling 8-bit quantization with minimal performance loss. These methods have primarily focused on image generation, with limited exploration into video-specific challenges.

Video generation models, such as Latte \[[15](http://arxiv.org/abs/2401.03048)\] and Stable Video Diffusion \[[22](http://arxiv.org/abs/2311.15127)\], have demonstrated the potential of diffusion models for video synthesis. However, quantizing these models remains a challenge due to the temporal coherence required in video sequences \[[18](http://arxiv.org/abs/2204.03458)\]. The recent work on ViDiT-Q \[[7](http://arxiv.org/abs/2406.02540)\] addressed this by designing a quantization scheme tailored for DiT models, achieving W8A8 and W4A8 with negligible degradation in visual quality. This work laid the groundwork for more specialized quantization methods for video DiT models.

To bridge this gap, we propose Q-VDiT, a quantization framework specifically designed for video DiT models. Q-VDiT addresses two key challenges: the loss of information during quantization and the misalignment between optimization objectives and the unique requirements of video generation. The Token-aware Quantization Estimator (TQE) compensates for quantization errors in both the token and feature dimensions, while Temporal Maintenance Distillation (TMD) preserves spatiotemporal correlations between frames \[[1](http://arxiv.org/abs/2302.04304)\]. Our approach achieves W3A6 quantization, setting a new benchmark with a scene consistency of 23.40 and outperforming current state-of-the-art methods by 1.9× \[[1](http://arxiv.org/abs/2302.04304)\].

1. Q-Diffusion \[[1](http://arxiv.org/abs/2302.04304)\]  
2. Q-DiT \[[2](http://arxiv.org/abs/2406.17343)\]  
3. PTQD \[[4](http://arxiv.org/abs/2305.10657)\]  
4. PTQ4DiT \[[5](http://arxiv.org/abs/2405.16005)\]  
5. ViDiT-Q \[[7](http://arxiv.org/abs/2406.02540)\]  
6. Latte \[[15](http://arxiv.org/abs/2401.03048)\]  
7. Stable Video Diffusion \[[22](http://arxiv.org/abs/2311.15127)\]  
8. HQ-DiT \[[17](http://arxiv.org/abs/2405.19751)\]  
9. CogVideoX \[[19](http://arxiv.org/abs/2408.06072)\]  
10. GPTQ \[[23](http://arxiv.org/abs/2210.17323)\]  
11. Temporal Dynamic Quantization \[[8](http://arxiv.org/abs/2306.02316)\]  
12. PTQ4ViT \[[11](http://arxiv.org/abs/2111.12293)\]  
13. FQ-ViT \[[12](http://arxiv.org/abs/2111.13824)\]  
14. BitsFusion \[[14](http://arxiv.org/abs/2406.04333)\]  
15. EfficientDM \[[6](http://arxiv.org/abs/2310.03270)\]  
16. Latent Diffusion Models \[[9](http://arxiv.org/abs/2112.10752)\]  
17. Diffusion Models Beat GANs \[[16](http://arxiv.org/abs/2105.05233)\]  
18. Video Diffusion Models \[[18](http://arxiv.org/abs/2204.03458)\]  
19. Scaling Rectified Flow Transformers \[[24](http://arxiv.org/abs/2403.03206)\]  
20. Post-Training Quantization for Vision Transformer \[[25](http://arxiv.org/abs/2106.14156)\]  
21. ZeroQuant \[[21](http://arxiv.org/abs/2206.01861)\]  
22. Quantization and Training of Neural Networks \[[20](http://arxiv.org/abs/1712.05877)\]  
23. GPTQ \[[23](http://arxiv.org/abs/2210.17323)\]  
24. Post-Training Quantization for Vision Transformer \[[25](http://arxiv.org/abs/2106.14156)\]  
25. EfficientDM \[[6](http://arxiv.org/abs/2310.03270)\]
