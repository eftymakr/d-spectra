## Related Works

Deploying large language models (LLMs) on edge devices presents significant challenges due to the limited storage, power, and computational capabilities of such hardware \[[19](http://arxiv.org/abs/2309.17453)\]. Prior work has explored various techniques to address these limitations, including quantization, sparsity, and efficient attention mechanisms. For instance, SmoothQuant enables post-training quantization of LLMs, achieving 8-bit weight and activation quantization with minimal accuracy loss \[[2](http://arxiv.org/abs/2211.10438)\]. Similarly, AWQ introduces activation-aware weight quantization, reducing model size while preserving performance \[[3](http://arxiv.org/abs/2306.00978)\]. These methods are critical for enabling efficient deployment on resource-constrained devices.

Efficient attention mechanisms are also essential for reducing memory and computational overhead. FlashAttention and FlashAttention-2 significantly improve the efficiency of attention operations by reducing memory usage and increasing parallelism \[[14](http://arxiv.org/abs/2205.14135)\]\[[4](http://arxiv.org/abs/2307.08691)\]. These techniques are particularly important for handling long sequences, which are common in real-world applications. Additionally, DejaVu leverages contextual sparsity to accelerate inference without compromising model quality or in-context learning ability \[[12](http://arxiv.org/abs/2310.17157)\]. This approach allows for significant speedups, especially for large models like OPT-175B.

Another important direction is the use of hardware-friendly quantization techniques that account for the characteristics of modern accelerators. OliVe introduces an outlier-victim pair quantization method that is optimized for hardware efficiency, achieving substantial speedups and energy savings compared to existing methods \[[7](http://arxiv.org/abs/2304.07493)\]. Similarly, LLM.int8() enables 8-bit matrix multiplication for Transformers, reducing memory usage by half while maintaining full precision performance \[[9](http://arxiv.org/abs/2208.07339)\]. These methods are crucial for deploying large models on devices with limited memory.

In addition to algorithmic improvements, hardware design plays a critical role in enabling efficient LLM inference. FTRANS leverages FPGA-based acceleration to achieve significant improvements in performance and energy efficiency compared to CPU and GPU \[[18](http://arxiv.org/abs/2007.08563)\]. DFX, a multi-FPGA appliance, further enhances the efficiency of transformer-based text generation by optimizing dataflow and model parallelism \[[20](http://arxiv.org/abs/2209.10797)\]. These hardware solutions are essential for addressing the computational demands of LLMs in edge environments.

Recent work has also focused on enabling efficient streaming inference for LLMs, which is important for applications such as multi-round dialogue. StreamingLLM introduces attention sinks to enable LLMs trained with finite attention windows to generalize to infinite sequences without fine-tuning \[[19](http://arxiv.org/abs/2309.17453)\]. This approach significantly improves the efficiency of long-sequence processing, making it suitable for real-time applications.

In summary, the related works highlight a range of techniques for improving the efficiency of LLM deployment on edge devices, including quantization, sparsity, efficient attention mechanisms, and hardware-friendly design. These approaches collectively address the challenges of limited storage, power, and computational resources, enabling the deployment of large models in resource-constrained environments.

References:
1. \[[19](http://arxiv.org/abs/2309.17453)\] Efficient Streaming Language Models with Attention Sinks
2. \[[2](http://arxiv.org/abs/2211.10438)\] SmoothQuant: Accurate and Efficient Post-Training Quantization for Large Language Models
3. \[[3](http://arxiv.org/abs/2306.00978)\] AWQ: Activation-aware Weight Quantization for On-Device LLM Compression and Acceleration
4. \[[4](http://arxiv.org/abs/2307.08691)\] FlashAttention-2: Faster Attention with Better Parallelism and Work Partitioning
5. \[[7](http://arxiv.org/abs/2304.07493)\] OliVe: Accelerating Large Language Models via Hardware-friendly Outlier-Victim Pair Quantization
6. \[[9](http://arxiv.org/abs/2208.07339)\] LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale
7. \[[12](http://arxiv.org/abs/2310.17157)\] Deja Vu: Contextual Sparsity for Efficient LLMs at Inference Time
8. \[[14](http://arxiv.org/abs/2205.14135)\] FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness
9. \[[18](http://arxiv.org/abs/2007.08563)\] FTRANS: energy-efficient acceleration of transformers using FPGA
10. \[[19](http://arxiv.org/abs/2309.17453)\] Efficient Streaming Language Models with Attention Sinks
