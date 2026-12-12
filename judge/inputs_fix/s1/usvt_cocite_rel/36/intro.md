## Related Works

Deploying large language models (LLMs) on edge devices presents significant challenges due to the limited storage, power, and computational capabilities of such hardware \[[1](http://arxiv.org/abs/2309.06180)\]. Several recent works have addressed these challenges by focusing on model compression, efficient inference, and hardware-software co-design. For instance, AWQ introduces an activation-aware weight quantization method that reduces model size while preserving performance, enabling efficient on-device deployment \[[2](http://arxiv.org/abs/2306.00978)\]. Similarly, SmoothQuant provides a post-training quantization solution that enables 8-bit weight and activation quantization, achieving up to 2x memory reduction and 1.56x speedup \[[3](http://arxiv.org/abs/2312.15234)\]. These methods are crucial for reducing the computational and memory footprint of LLMs, making them more suitable for edge deployment.

Efficient memory management is another critical aspect of deploying LLMs, particularly for serving large models at scale. PagedAttention, inspired by virtual memory techniques, enables near-zero waste in KV cache memory and allows flexible sharing of memory across requests, improving throughput \[[4](http://arxiv.org/abs/2211.10438)\]. Additionally, FlashAttention and FlashAttention-2 address the quadratic memory and runtime complexity of attention mechanisms by introducing IO-aware tiling and better work partitioning, achieving significant speedups and memory savings \[[5](http://arxiv.org/abs/2312.11514)\]\[[6](http://arxiv.org/abs/2307.09288)\]. These techniques are essential for optimizing the performance of LLMs on resource-constrained devices.

Hardware acceleration has also been explored to improve the efficiency of LLM inference. FTRANS proposes an efficient acceleration framework for transformer-based models using FPGAs, achieving up to 81× improvement in energy efficiency compared to GPUs \[[7](http://arxiv.org/abs/2307.08691)\]. Similarly, DFX presents a multi-FPGA appliance that accelerates text generation with low latency and high throughput, demonstrating superior performance over GPU-based solutions \[[8](http://arxiv.org/abs/2309.17453)\]. These hardware designs are important for enabling efficient inference of large models on edge devices with limited resources.

Moreover, quantization and sparsity techniques have been widely studied to reduce the computational and memory requirements of LLMs. LLM.int8() enables 8-bit matrix multiplication for transformers, reducing memory usage by half while maintaining full precision performance \[[9](http://arxiv.org/abs/2310.17157)\]. DejaVu introduces contextual sparsity, allowing for efficient inference by exploiting input-dependent sparsity patterns without compromising model quality \[[10](https://www.semanticscholar.org/paper/5af69480a7ae3b571df6782a11ec4437b386a7d9)\]. These methods are vital for deploying LLMs on edge devices with limited hardware capabilities.

In addition, efficient attention mechanisms are crucial for reducing the computational overhead of LLMs. SpAtten introduces an efficient sparse attention architecture with cascade token and head pruning, achieving significant reductions in DRAM access and energy consumption \[[11](http://arxiv.org/abs/2208.07339)\]. A^3 accelerates attention mechanisms using algorithmic approximation and hardware specialization, achieving multiple orders of magnitude improvements in energy efficiency \[[12](http://arxiv.org/abs/2204.02311)\]. These techniques are essential for optimizing the performance of LLMs on edge devices.

Finally, full-stack optimization approaches have been proposed to improve the efficiency of Transformer inference. A survey on full-stack optimization highlights various methods for improving the performance and energy efficiency of Transformer models, including architectural changes, hardware-aware design, and domain-specific accelerators \[[13](http://arxiv.org/abs/2211.17192)\]. These approaches are important for enabling efficient deployment of LLMs on edge devices.

### References

1. \[[1](http://arxiv.org/abs/2309.06180)\] Llama 2: Open Foundation and Fine-Tuned Chat Models  
2. \[[2](http://arxiv.org/abs/2306.00978)\] AWQ: Activation-aware Weight Quantization for On-Device LLM Compression and Acceleration  
3. \[[3](http://arxiv.org/abs/2312.15234)\] SmoothQuant: Accurate and Efficient Post-Training Quantization for Large Language Models  
4. \[[4](http://arxiv.org/abs/2211.10438)\] Efficient Memory Management for Large Language Model Serving with PagedAttention  
5. \[[5](http://arxiv.org/abs/2312.11514)\] FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness  
6. \[[6](http://arxiv.org/abs/2307.09288)\] FlashAttention-2: Faster Attention with Better Parallelism and Work Partitioning  
7. \[[7](http://arxiv.org/abs/2307.08691)\] FTRANS: energy-efficient acceleration of transformers using FPGA  
8. \[[8](http://arxiv.org/abs/2309.17453)\] DFX: A Low-latency Multi-FPGA Appliance for Accelerating Transformer-based Text Generation  
9. \[[9](http://arxiv.org/abs/2310.17157)\] LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale  
10. \[[10](https://www.semanticscholar.org/paper/5af69480a7ae3b571df6782a11ec4437b386a7d9)\] Deja Vu: Contextual Sparsity for Efficient LLMs at Inference Time  
11. \[[11](http://arxiv.org/abs/2208.07339)\] SpAtten: Efficient Sparse Attention Architecture with Cascade Token and Head Pruning  
12. \[[12](http://arxiv.org/abs/2204.02311)\] A^3: Accelerating Attention Mechanisms in Neural Networks with Approximation  
13. \[[13](http://arxiv.org/abs/2211.17192)\] Full Stack Optimization of Transformer Inference: a Survey
