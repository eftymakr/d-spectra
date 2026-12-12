## Related Works

Deploying large language models (LLMs) on edge devices has been a focal point of recent research due to the increasing demand for privacy-preserving and low-latency inference \[[1](http://arxiv.org/abs/2505.03745)\]. However, the computational and memory demands of LLMs pose significant challenges for resource-constrained edge hardware \[[2](http://arxiv.org/abs/2312.11514)\]. Several approaches have been proposed to address these challenges, primarily focusing on algorithmic optimizations, hardware acceleration, and efficient memory management.

Algorithmic optimizations such as pruning, quantization, and attention mechanism improvements have been widely explored to reduce the computational footprint of LLMs \[[3](http://arxiv.org/abs/2408.00462)\]. For example, $\Lambda$-shaped attention and W2A8KV4 quantization have been introduced to minimize memory and bandwidth usage during inference \[[1](http://arxiv.org/abs/2505.03745)\]. These techniques are critical for enabling efficient inference on edge devices with limited resources \[[4](http://arxiv.org/abs/2410.00531)\]. Additionally, activation sparsity has emerged as a promising method to further compress models while maintaining high accuracy \[[17](http://arxiv.org/abs/2412.12178)\].

Hardware acceleration has also been a key area of research, with FPGA and ASIC-based accelerators being proposed to enhance the performance of LLM inference \[[5](http://arxiv.org/abs/2409.15654)\]. FPGA-based accelerators, in particular, offer reconfigurability and flexibility, allowing for tailored optimizations that match the specific requirements of LLMs \[[6](http://arxiv.org/abs/2406.01698)\]. The design of dedicated hardware accelerators, such as the SECDA-LLM platform, has enabled significant improvements in inference speed and energy efficiency \[[7](http://arxiv.org/abs/2410.04466)\]. Moreover, the integration of hardware-aware techniques, such as in-flash computing and on-die ECC, has further improved the efficiency of LLM deployment on edge devices \[[8](http://arxiv.org/abs/1806.07840)\].

Memory management remains a critical challenge in LLM deployment, especially for long-context generation \[[9](http://arxiv.org/abs/2404.14294)\]. Techniques such as PagedAttention and KV cache management have been introduced to optimize memory usage by reducing fragmentation and enabling efficient sharing of cache across requests \[[10](http://arxiv.org/abs/2502.15816)\]. These methods are essential for supporting real-time and long-context inference on edge devices \[[11](http://arxiv.org/abs/2009.00278)\]. Additionally, sub-matrix partitioning and scaling strategies have been proposed to reduce memory access and computation, significantly improving the efficiency of LLM inference \[[12](http://arxiv.org/abs/2302.00282)\].

Collaborative inference across multiple edge devices has also been explored to address the limitations of individual devices \[[13](http://arxiv.org/abs/2012.03257)\]. Techniques such as distributed CNN inference and cooperative DNN inference have been developed to leverage the combined resources of multiple edge devices, improving both performance and energy efficiency \[[14](https://www.semanticscholar.org/paper/5855287706e30aab1ba0478543027cc2abc7b6c0)\]. These approaches are particularly relevant for deploying large-scale LLMs on resource-constrained edge platforms \[[15](http://arxiv.org/abs/2410.06270)\].

In summary, the deployment of LLMs on edge devices has been addressed through a combination of algorithmic, hardware, and system-level optimizations. These approaches collectively aim to reduce latency, improve energy efficiency, and ensure high accuracy, making LLMs more viable for real-world applications \[[16](http://arxiv.org/abs/2402.16363)\].

References:
1. \[[1](http://arxiv.org/abs/2505.03745)\] AccLLM: Accelerating Long-Context LLM Inference via Algorithm-Hardware Co-Design
2. \[[2](http://arxiv.org/abs/2312.11514)\] LLM in a flash: Efficient Large Language Model Inference with Limited Memory
3. \[[3](http://arxiv.org/abs/2408.00462)\] Designing Efficient LLM Accelerators for Edge Devices
4. \[[4](http://arxiv.org/abs/2410.00531)\] TPI-LLM: Serving 70B-scale LLMs Efficiently on Low-resource Edge Devices
5. \[[5](http://arxiv.org/abs/2409.15654)\] Cambricon-LLM: A Chiplet-Based Hybrid Architecture for On-Device Inference of 70B LLM
6. \[[6](http://arxiv.org/abs/2406.01698)\] Demystifying AI Platform Design for Distributed Inference of Next-Generation LLM models
7. \[[7](http://arxiv.org/abs/2410.04466)\] Large Language Model Inference Acceleration: A Comprehensive Hardware Perspective
8. \[[8](http://arxiv.org/abs/1806.07840)\] Edge Intelligence: On-Demand Deep Learning Model Co-Inference with Device-Edge Synergy
9. \[[9](http://arxiv.org/abs/2404.14294)\] A Survey on Efficient Inference for Large Language Models
10. \[[10](http://arxiv.org/abs/2502.15816)\] GenAI at the Edge: Comprehensive Survey on Empowering Edge Devices
11. \[[11](http://arxiv.org/abs/2009.00278)\] Poster: Scaling Up Deep Neural Network optimization for Edge Inference
12. \[[12](http://arxiv.org/abs/2302.00282)\] Xenos: Dataflow-Centric Optimization to Accelerate Model Inference on Edge Devices
13. \[[13](http://arxiv.org/abs/2012.03257)\] CoEdge: Cooperative DNN Inference With Adaptive Workload Partitioning Over Heterogeneous Edge Devices
14. \[[14](https://www.semanticscholar.org/paper/5855287706e30aab1ba0478543027cc2abc7b6c0)\] Automated Exploration and Implementation of Distributed CNN Inference at the Edge
15. \[[15](http://arxiv.org/abs/2410.06270)\] MC-MoE: Mixture Compressor for Mixture-of-Experts LLMs Gains More
16. \[[16](http://arxiv.org/abs/2402.16363)\] LLM Inference Unveiled: Survey and Roofline Model Insights
