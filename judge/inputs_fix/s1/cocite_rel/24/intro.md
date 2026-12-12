## Related Works

Diffusion models have gained significant traction in image and video generation due to their ability to produce high-quality outputs \[[13](http://arxiv.org/abs/2105.05233)\]. However, their deployment on edge devices is hindered by their large parameter counts and high computational demands \[[1](http://arxiv.org/abs/2302.04304)\]. To address this, quantization has emerged as a promising approach to reduce model size and accelerate inference by lowering the bit-width of model parameters \[[14](http://arxiv.org/abs/2106.14156)\]. While post-training quantization (PTQ) has been successfully applied to image generation models, its generalization to video generation tasks remains limited \[[20](http://arxiv.org/abs/2406.02540)\]. This is primarily due to two challenges: the loss of information during quantization and the misalignment between optimization objectives and the unique requirements of video generation \[[1](http://arxiv.org/abs/2302.04304)\].

Existing PTQ methods for diffusion models, such as Q-Diffusion \[[1](http://arxiv.org/abs/2302.04304)\], PTQ4DiT \[[2](http://arxiv.org/abs/2405.16005)\], and PTQD \[[4](http://arxiv.org/abs/2305.10657)\], have made strides in reducing the bit-width of diffusion models while maintaining performance. For instance, Q-Diffusion compresses full-precision diffusion models into 4-bit while maintaining comparable performance \[[1](http://arxiv.org/abs/2302.04304)\]. PTQ4DiT, on the other hand, successfully quantizes DiTs to 8-bit precision (W8A8) and further enables 4-bit weight precision (W4A8) \[[2](http://arxiv.org/abs/2405.16005)\]. PTQD introduces a unified formulation for quantization noise and diffusion perturbed noise, improving the quality of quantized diffusion models \[[4](http://arxiv.org/abs/2305.10657)\]. These methods, however, do not directly address the unique challenges of video generation, such as maintaining spatiotemporal consistency across frames \[[20](http://arxiv.org/abs/2406.02540)\].

Recent work on vision transformers (ViTs) has also explored quantization techniques to reduce computational costs. PTQ4ViT \[[8](http://arxiv.org/abs/2111.12293)\] and FQ-ViT \[[11](http://arxiv.org/abs/2111.13824)\] have demonstrated that quantization can be effectively applied to ViTs with minimal accuracy degradation. These methods use techniques such as twin uniform quantization and log-int-softmax to handle the non-Gaussian distribution of activation values in ViTs. While these methods are promising, they have not been specifically tailored for video generation tasks \[[20](http://arxiv.org/abs/2406.02540)\].

In the context of diffusion transformers (DiTs), Q-DiT \[[9](http://arxiv.org/abs/2406.17343)\] and ViDiT-Q \[[20](http://arxiv.org/abs/2406.02540)\] have been proposed to address the challenges of quantization in DiT models. Q-DiT introduces automatic quantization granularity allocation and sample-wise dynamic activation quantization to handle the spatial and temporal variance in DiT models. ViDiT-Q, on the other hand, is specifically designed for DiT models used in image and video generation, achieving W8A8 and W4A8 with negligible degradation in visual quality \[[20](http://arxiv.org/abs/2406.02540)\]. These methods, however, do not directly address the spatiotemporal consistency required for video generation.

To overcome these limitations, we propose Q-VDiT, a quantization framework specifically designed for video DiT models. Q-VDiT addresses the loss of information during quantization and the misalignment between optimization objectives and the unique requirements of video generation \[[1](http://arxiv.org/abs/2302.04304)\]. By introducing the Token-aware Quantization Estimator (TQE) and Temporal Maintenance Distillation (TMD), Q-VDiT ensures that the spatiotemporal correlations between frames are preserved, enabling the optimization of each frame with respect to the overall video context \[[1](http://arxiv.org/abs/2302.04304)\].

### References

1. Q-Diffusion: Quantizing Diffusion Models [http://arxiv.org/abs/2302.04304]  
2. PTQ4DiT: Post-training Quantization for Diffusion Transformers [http://arxiv.org/abs/2405.16005]  
3. Post-Training Quantization on Diffusion Models [http://arxiv.org/abs/2211.15736]  
4. PTQD: Accurate Post-Training Quantization for Diffusion Models [http://arxiv.org/abs/2305.10657]  
5. EfficientDM: Efficient Quantization-Aware Fine-Tuning of Low-Bit Diffusion Models [http://arxiv.org/abs/2310.03270]  
6. Temporal Dynamic Quantization for Diffusion Models [http://arxiv.org/abs/2306.02316]  
7. High-Resolution Image Synthesis with Latent Diffusion Models [http://arxiv.org/abs/2112.10752]  
8. PTQ4ViT: Post-training Quantization for Vision Transformers with Twin Uniform Quantization [http://arxiv.org/abs/2111.12293]  
9. Q-DiT: Accurate Post-Training Quantization for Diffusion Transformers [http://arxiv.org/abs/2406.17343]  
10. Scalable Diffusion Models with Transformers [http://arxiv.org/abs/2212.09748]  
11. FQ-ViT: Post-Training Quantization for Fully Quantized Vision Transformer [http://arxiv.org/abs/2111.13824]  
12. Video Diffusion Models [http://arxiv.org/abs/2204.03458]  
13. Diffusion Models Beat GANs on Image Synthesis [http://arxiv.org/abs/2105.05233]  
14. Post-Training Quantization for Vision Transformer [http://arxiv.org/abs/2106.14156]  
15. A White Paper on Neural Network Quantization [http://arxiv.org/abs/2106.08295]  
16. Latte: Latent Diffusion Transformer for Video Generation [http://arxiv.org/abs/2401.03048]  
17. Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference [http://arxiv.org/abs/1712.05877]  
18. All are Worth Words: A ViT Backbone for Diffusion Models [http://arxiv.org/abs/2209.12152]  
19. Align Your Latents: High-Resolution Video Synthesis with Latent Diffusion Models [http://arxiv.org/abs/2304.08818]  
20. ViDiT-Q: Efficient and Accurate Quantization of Diffusion Transformers for Image and Video Generation [http://arxiv.org/abs/2406.02540]
