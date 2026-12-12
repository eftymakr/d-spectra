## Related Works

Deploying large language models (LLMs) on edge devices has garnered significant attention due to its potential to enhance privacy and reduce latency \[[1](http://arxiv.org/abs/2505.03745)\]. However, the computational and memory demands of LLMs pose significant challenges for resource-constrained edge hardware \[[2](http://arxiv.org/abs/2408.00462)\]. Several recent works have explored techniques to optimize LLM inference on edge devices, focusing on both algorithmic and hardware-level improvements.

Early efforts in this domain focused on reducing the computational footprint of LLMs through model compression techniques such as pruning and quantization \[[3](http://arxiv.org/abs/2410.00531)\]. Pruning methods aim to remove redundant parameters, while quantization reduces the precision of weights and activations to lower memory and bandwidth usage \[[4](http://arxiv.org/abs/2409.15654)\]. These techniques have been applied to various LLM architectures, including transformer-based models \[[5](http://arxiv.org/abs/2406.01698)\]. However, these methods often require careful tuning to maintain model accuracy \[[6](http://arxiv.org/abs/2410.04466)\].

Hardware acceleration has also been a key area of research for improving LLM inference on edge devices. FPGA-based accelerators have been proposed as a viable solution due to their reconfigurability and ability to support model-specific optimizations \[[7](http://arxiv.org/abs/1806.07840)\]. For instance, AccLLM leverages an FPGA-based accelerator with a reconfigurable computing engine (RCE) to support algorithmic innovations such as $\Lambda$-shaped attention and W2A8KV4 quantization \[[1](http://arxiv.org/abs/2505.03745)\]. Similarly, SECDA-LLM introduces a new design platform to streamline the development of FPGA-based LLM accelerators, demonstrating significant latency improvements over CPU-based inference \[[2](http://arxiv.org/abs/2408.00462)\].

Another approach to edge inference involves distributed computing and collaborative inference across multiple devices \[[3](http://arxiv.org/abs/2410.00531)\]. TPI-LLM, for example, employs tensor parallelism to enable the inference of 70B-scale models on memory-limited devices, reducing peak memory usage by 90% \[[4](http://arxiv.org/abs/2409.15654)\]. Similarly, Jupiter introduces a pipelined architecture to optimize both the prefill and decoding phases of generative LLMs, achieving up to 26.1× latency reduction \[[5](http://arxiv.org/abs/2406.01698)\]. These approaches highlight the importance of system-level optimizations to balance latency, energy consumption, and model accuracy.

Recent work has also focused on hardware-aware pruning techniques to improve inference efficiency on resource-constrained devices \[[6](http://arxiv.org/abs/2410.04466)\]. HAPM proposes a hardware-aware pruning algorithm that achieves a 45% improvement in inference time compared to standard pruning methods \[[7](http://arxiv.org/abs/1806.07840)\]. Similarly, AMED introduces an automatic mixed-precision quantization method that optimizes the trade-off between accuracy and hardware efficiency \[[8](http://arxiv.org/abs/2502.15816)\]. These methods demonstrate the potential of combining algorithmic and hardware-level optimizations to enhance LLM performance on edge devices.

In addition to algorithmic and hardware-level improvements, there has been growing interest in the design of efficient inference frameworks and software stacks for edge deployment \[[9](http://arxiv.org/abs/2009.00278)\]. For example, the llama.cpp framework has been adapted for FPGA-based accelerators, enabling efficient inference on low-resource devices \[[10](http://arxiv.org/abs/2302.00282)\]. These frameworks often incorporate techniques such as speculative decoding and batched inference to improve performance \[[11](http://arxiv.org/abs/2412.12178)\].

Overall, the body of work on edge LLM deployment highlights the need for a holistic approach that integrates algorithmic, hardware, and system-level optimizations to achieve efficient and accurate inference on resource-constrained devices \[[12](http://arxiv.org/abs/2401.09890)\].

References:
1. \[[1](http://arxiv.org/abs/2505.03745)\] Document 1
2. \[[2](http://arxiv.org/abs/2408.00462)\] Document 2
3. \[[3](http://arxiv.org/abs/2410.00531)\] Document 3
4. \[[4](http://arxiv.org/abs/2409.15654)\] Document 4
5. \[[5](http://arxiv.org/abs/2406.01698)\] Document 5
6. \[[6](http://arxiv.org/abs/2410.04466)\] Document 6
7. \[[7](http://arxiv.org/abs/1806.07840)\] Document 7
8. \[[8](http://arxiv.org/abs/2502.15816)\] Document 8
9. \[[9](http://arxiv.org/abs/2009.00278)\] Document 9
10. \[[10](http://arxiv.org/abs/2302.00282)\] Document 10
11. \[[11](http://arxiv.org/abs/2412.12178)\] Document 11
12. \[[12](http://arxiv.org/abs/2401.09890)\] Document 12
