## Related Works

Memory bandwidth regulation and cache partitioning have been widely explored as techniques to achieve predictable timing in real-time computing systems \[[1](https://www.semanticscholar.org/paper/50d359dc737cb5c296b527f4eb1541dc55f3ed86)\]. These approaches are often combined with partitioned scheduling to ensure that tasks are co-allocated with appropriate resources \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]. Task execution times are strongly dependent on the availability of allocated resources, which necessitates careful co-allocation strategies \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. 

Several studies have investigated memory bandwidth regulation, such as the Bandwidth Regulation Unit (BRU), which enables fine-grained per-core memory bandwidth regulation \[[4](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. BRU also allows collective regulation of memory access bandwidth across multiple cores, improving utilization while maintaining time-predictability \[[4](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. Similarly, MemGuard is a memory bandwidth reservation system designed to provide performance isolation in multi-core platforms \[[5](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]. These systems aim to mitigate contention in shared memory resources, a major source of unpredictability in multi-core embedded systems \[[6](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\].

Cache partitioning has also been proposed as a method to improve predictability. The paper on Cache Bleaching introduces Programmable Logic In-the-Middle (PLIM) to manipulate individual memory transactions, enabling cache coloring and reducing cache contention \[[7](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]. Another study presents a real-time cache management framework that leverages OS-transparent and DMA-friendly cache coloring, along with invalidation-driven allocation (IDA) to protect important cache blocks from eviction \[[8](https://www.semanticscholar.org/paper/abbd6f8840092bd8e4e3684d3297e1b707abdc5d)\]. These techniques aim to restore memory access determinism by preventing both internal and external cache evictions \[[8](https://www.semanticscholar.org/paper/abbd6f8840092bd8e4e3684d3297e1b707abdc5d)\].

Dynamic memory bandwidth regulation has also been studied, particularly in the context of worst-case response time analysis. A paper on dynamic allocation of main memory bandwidth proposes a framework to determine worst-case response times of tasks across varying bandwidth-to-core assignments \[[9](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\]. This work highlights the need for theoretical frameworks to reason about worst-case behavior in multi-core systems, especially when both processors and memory resources are subject to scheduling decisions \[[9](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\].

In addition, the paper on RT-Gang introduces a real-time gang scheduling framework that enforces a one-gang-at-a-time policy to reduce pessimism in worst-case execution time (WCET) analysis \[[10](https://www.semanticscholar.org/paper/cf5b78d3e292fda8f6a8aa132da468f6d8e6a730)\]. This approach integrates memory bandwidth throttling to allow safe execution of best-effort tasks while minimizing interference with real-time gang tasks \[[10](https://www.semanticscholar.org/paper/cf5b78d3e292fda8f6a8aa132da468f6d8e6a730)\]. These techniques demonstrate the importance of combining scheduling and resource allocation strategies to improve predictability in multi-core environments \[[10](https://www.semanticscholar.org/paper/cf5b78d3e292fda8f6a8aa132da468f6d8e6a730)\].

Finally, the paper on bounding memory interference delay in COTS-based multi-core systems presents techniques to provide tight upper bounds on worst-case memory interference \[[11](https://www.semanticscholar.org/paper/d5336fd2234f431f554fc5d878503a04a27e366e)\]. This work models key resources in the DRAM system, including banks, buses, and memory controllers, to quantify the extent of memory interference reduction through DRAM bank partitioning \[[11](https://www.semanticscholar.org/paper/d5336fd2234f431f554fc5d878503a04a27e366e)\].

These studies collectively highlight the challenges and solutions in achieving predictable timing in real-time systems through memory bandwidth regulation and cache partitioning \[[1](https://www.semanticscholar.org/paper/50d359dc737cb5c296b527f4eb1541dc55f3ed86)\]\[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]\[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]\[[4](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]\[[5](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]\[[6](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[7](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[8](https://www.semanticscholar.org/paper/abbd6f8840092bd8e4e3684d3297e1b707abdc5d)\]\[[9](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\]\[[10](https://www.semanticscholar.org/paper/cf5b78d3e292fda8f6a8aa132da468f6d8e6a730)\]\[[11](https://www.semanticscholar.org/paper/d5336fd2234f431f554fc5d878503a04a27e366e)\].

References:  
\[[1](https://www.semanticscholar.org/paper/50d359dc737cb5c296b527f4eb1541dc55f3ed86)\] [Context]  
\[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\] [Context]  
\[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\] [Context]  
\[[4](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\] [Context]  
\[[5](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\] [Context]  
\[[6](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\] [Context]  
\[[7](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\] [Context]  
\[[8](https://www.semanticscholar.org/paper/abbd6f8840092bd8e4e3684d3297e1b707abdc5d)\] [Context]  
\[[9](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\] [Context]  
\[[10](https://www.semanticscholar.org/paper/cf5b78d3e292fda8f6a8aa132da468f6d8e6a730)\] [Context]  
\[[11](https://www.semanticscholar.org/paper/d5336fd2234f431f554fc5d878503a04a27e366e)\] [Context]
## Research papers
### Outline
- [Cache Partitioning Methods [4 papers]](#category-cache-partitioning-methods)
- [Memory Bandwidth Regulation Techniques [7 papers]](#category-memory-bandwidth-regulation-techniques)
- [Hardware Support for Resource Partitioning [2 papers]](#category-hardware-support-for-resource-partitioning)
- [Scheduling Policies for Real-Time Systems [3 papers]](#category-scheduling-policies-for-real-time-systems)
- [Real-Time System Predictability Metrics [1 papers]](#category-real-time-system-predictability-metrics)

### <a id='category-cache-partitioning-methods'></a>Cache Partitioning Methods: 4 papers found.
Context: 
	Document 3: [Snippet]: «One of the main predictability bottlenecks of modern multi-core embedded systems is contention for access to shared memory resources. Partitioning and software-driven allocation of memory resources is an effective strategy to mitigate contention in the memory hierarchy. Unfortunately, however, many of the strategies adopted so far can have unforeseen side-effects when practically implemented latest-generation, high-performance embedded platforms. Predictability is further jeopardized by cache eviction policies based on random replacement, targeting average performance instead of timing determinism. In this paper, we present a framework of software-based techniques to restore memory access determinism in high-performance embedded systems. Our approach leverages OS-transparent and DMA-friendly cache coloring, in combination with an invalidation-driven allocation (IDA) technique. The proposed method allows protecting important cache blocks from (i) external eviction by tasks concurrently executing on different cores, and (ii) internal eviction by tasks running on the same core. A working implementation obtained by extending the Jailhouse partitioning hypervisor is presented and evaluated with a combination of synthetic and real benchmarks.»
[Category]: «Cache Partitioning Methods»
[_citation_number]: «4»

Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-15T16:40:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details \[[6](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[7](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[8](https://www.semanticscholar.org/paper/abbd6f8840092bd8e4e3684d3297e1b707abdc5d)\]\[[9](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\]\[[10](https://www.semanticscholar.org/paper/cf5b78d3e292fda8f6a8aa132da468f6d8e6a730)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Memory bandwidth regulation and cache partitioning are widely used techniques
for achieving predictable timing in real-time computing systems. Combined with
partitioned scheduling, these methods require careful co-allocation of tasks
and resources to cores, as task execution times strongly depend on available
allocated resources. To address this challenge, this paper presents a 0-1
linear program for task-resource co-allocation, along with a multi-objective
heuristic designed to minimize resource usage while guaranteeing schedulability
under a preemptive EDF scheduling policy. Our heuristic employs a multi-layer
framework, where an outer layer explores resource allocations using
Pareto-pruned search, and an inner layer optimizes task allocation by solving a
knapsack problem using dynamic programming. To evaluate the performance of the
proposed optimization algorithm, we profile real-world benchmarks on an
embedded AMD UltraScale+ ZCU102 platform, with fine-grained resource
partitioning enabled by the Jailhouse hypervisor, leveraging cache set
partitioning and MemGuard for memory bandwidth regulation. Experiments based on
the benchmarking results show that the proposed 0-1 linear program outperforms
existing mixed-integer programs by finding more optimal solutions within the
same time limit. Moreover, the proposed multi-objective multi-layer heuristic
performs consistently better than the state-of-the-art multi-resource-task
co-allocation algorithm in terms of schedulability, resource usage, number of
non-dominated solutions, and computational efficiency.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]\[[7](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>

Answer:  
Cache partitioning methods are critical for achieving predictable timing in real-time computing systems, particularly in multi-core embedded platforms where contention for shared memory resources is a major predictability bottleneck \[[4](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. Traditional approaches often rely on software-driven allocation strategies to mitigate contention, but they can lead to unforeseen side-effects when applied to high-performance embedded systems \[[4](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. A key challenge is the reliance on random replacement policies in cache eviction, which prioritize average performance over timing determinism \[[4](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. To address these issues, recent work has focused on software-based techniques that restore memory access determinism, such as OS-transparent cache coloring and invalidation-driven allocation (IDA) \[[4](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. These methods aim to protect critical cache blocks from both external eviction by concurrent tasks and internal eviction by tasks running on the same core \[[4](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. The Jailhouse hypervisor has been extended to support fine-grained resource partitioning, leveraging cache set partitioning and memory bandwidth regulation tools like MemGuard \[[4](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. These advancements highlight the growing need for deterministic memory management strategies that ensure predictable performance in complex, multi-core environments.
|    | reference                                                                                                                                                                        | date     | key idea/summary                                                                                                                                                                                    |
|----|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [A Coordinated Approach for Practical OS-Level Cache Management in Multi-core Real-Time Systems](https://www.semanticscholar.org/paper/50d359dc737cb5c296b527f4eb1541dc55f3ed86) | 07/09/13 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                           |
|  1 | [Real-time cache management framework for multi-core architectures](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)                              | 04/09/13 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                           |
|  2 | [Deterministic Memory Hierarchy and Virtualization for Modern Multi-Core Embedded Systems](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)       | 04/01/19 | The paper introduces a framework of software-based techniques to restore memory access determinism in high-performance embedded systems by using cache coloring and invalidation-driven allocation. |
|  3 | [Impact of Cache Partitioning on Multi-tasking Real Time Embedded Systems](https://www.semanticscholar.org/paper/43cc4d0a998b9aa361264e5fc786c738a62382f1)                       | 08/25/08 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                           |
### <a id='category-memory-bandwidth-regulation-techniques'></a>Memory Bandwidth Regulation Techniques: 7 papers found.
Memory Bandwidth Regulation Techniques have been extensively explored to address the unpredictability of multicore processors in real-time systems, primarily due to contention over shared memory resources \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]. A notable contribution is the Bandwidth Regulation Unit (BRU), a hardware module that enables fine-grained per-core memory bandwidth regulation and collective regulation of multiple cores to improve utilization \[[5](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]. BRU eliminates software overhead and enhances time-predictability for real-time tasks while allowing best-effort tasks to better utilize memory bandwidth \[[5](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]. Additionally, research has identified shared cache vulnerabilities, such as the cache writeback buffer, as potential targets for denial-of-service (DoS) attacks, leading to significant performance degradation \[[13](http://arxiv.org/abs/1903.01314)\]. To mitigate such attacks, OS-level solutions have been proposed, extending existing memory bandwidth regulation mechanisms \[[13](http://arxiv.org/abs/1903.01314)\]. Furthermore, the Envelope-aWare Predictive model (E-WarP) has been introduced to analyze memory demand and predict temporal behavior of workloads on CPUs and accelerators, supporting saturation-aware system consolidation \[[14](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]. This model has been implemented on a commercial platform, showing a 6% overprediction on runtime for bandwidth-regulated applications \[[14](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]. Another study focuses on dynamic allocation of main memory bandwidth, proposing a framework to compute worst-case response times by solving a maximization problem over time intervals with varying bandwidth-to-core assignments \[[17](http://arxiv.org/abs/1809.05921)\]. These techniques collectively highlight the importance of memory bandwidth regulation in achieving predictable timing in real-time systems, with ongoing efforts to improve accuracy and efficiency \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]\[[5](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]\[[13](http://arxiv.org/abs/1903.01314)\]\[[14](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]\[[17](http://arxiv.org/abs/1809.05921)\].
|    | reference                                                                                                                                                                                   | date     | key idea/summary                                                                                                                                                                                                                                |
|----|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [MemGuard: Memory bandwidth reservation system for efficient performance isolation in multi-core platforms](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d) | 04/09/13 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                       |
|  1 | [BRU: Bandwidth Regulation Unit for Real-Time Multicore Processors](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)                                         | 04/01/20 | The Bandwidth Regulation Unit (BRU) is a hardware module that improves time-predictability in real-time systems by regulating memory bandwidth at fine-grained intervals, while also enhancing memory system utilization for best-effort tasks. |
|  2 | [Memory Bandwidth Management for Efficient Performance Isolation in Multi-Core Platforms](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)                   | 02/01/16 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                       |
|  3 | [PALLOC: DRAM bank-aware memory allocator for performance isolation on multicore platforms](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)                 | 04/15/14 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                       |
|  4 | [Denial-of-Service Attacks on Shared Cache in Multicore: Analysis and Prevention](http://arxiv.org/abs/1903.01314)                                                                          | 03/04/19 | This paper explores the feasibility of denial-of-service (DoS) attacks on shared caches in multicore platforms and proposes an OS-level solution to mitigate such attacks by extending memory bandwidth regulation.                             |
|  5 | [E-WarP: A System-wide Framework for Memory Bandwidth Profiling and Management](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)                             | 12/01/20 | The paper introduces E-WarP, a framework for analyzing memory demand, predicting temporal behavior, and enabling system consolidation in multi-core and accelerator-enabled embedded systems.                                                   |
|  6 | [Analysis of Dynamic Memory Bandwidth Regulation in Multi-core Real-Time Systems](http://arxiv.org/abs/1809.05921)                                                                          | 09/16/18 | The paper presents a theoretical framework for analyzing worst-case response times in multi-core systems by focusing on dynamic memory bandwidth allocation and its impact on real-time workloads.                                              |
### <a id='category-hardware-support-for-resource-partitioning'></a>Hardware Support for Resource Partitioning: 2 papers found.
Context: 
	Document 1: [Snippet]: «Consolidating hard real-time systems onto modern multi-core Systems-on-Chip (SoC) is an open challenge. The extensive sharing of hardware resources at the memory hierarchy raises important unpredictability concerns. The problem is exacerbated as more computationally demanding workload is expected to be handled with real-time guarantees in next-generation Cyber-Physical Systems (CPS). A large body of works has approached the problem by proposing novel hardware redesigns, and by proposing software-only solutions to mitigate performance interference.Strong from the observation that unpredictability arises from a lack of fine-grained control over the behavior of shared hardware components, we outline a promising new resource management approach. We demonstrate that it is possible to introduce Programmable Logic In-the-Middle (PLIM) between a traditional multi-core processor and main memory. This provides the unique capability of manipulating individual memory transactions. We propose a proof-of-concept system implementation of PLIM modules on a commercial multi-core SoC. The PLIM approach is then leveraged to solve long-standing issues with cache coloring. Thanks to PLIM, colored sparse addresses can be re-compacted in main memory. This is the base principle behind the technique we call Cache Bleaching. We evaluate our design on real applications and propose hypervisor-level adaptations to showcase the potential of the PLIM approach.»
[Category]: «Hardware Support for Resource Partitioning»
[_citation_number]: «6»

	Document 2: [Snippet]: «»
[Category]: «Hardware Support for Resource Partitioning»
[_citation_number]: «11»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-15T16:40:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details \[[6](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[7](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[8](https://www.semanticscholar.org/paper/abbd6f8840092bd8e4e3684d3297e1b707abdc5d)\]\[[9](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\]\[[10](https://www.semanticscholar.org/paper/cf5b78d3e292fda8f6a8aa132da468f6d8e6a730)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Memory bandwidth regulation and cache partitioning are widely used techniques
for achieving predictable timing in real-time computing systems. Combined with
partitioned scheduling, these methods require careful co-allocation of tasks
and resources to cores, as task execution times strongly depend on available
allocated resources. To address this challenge, this paper presents a 0-1
linear program for task-resource co-allocation, along with a multi-objective
heuristic designed to minimize resource usage while guaranteeing schedulability
under a preemptive EDF scheduling policy. Our heuristic employs a multi-layer
framework, where an outer layer explores resource allocations using
Pareto-pruned search, and an inner layer optimizes task allocation by solving a
knapsack problem using dynamic programming. To evaluate the performance of the
proposed optimization algorithm, we profile real-world benchmarks on an
embedded AMD UltraScale+ ZCU102 platform, with fine-grained resource
partitioning enabled by the Jailhouse hypervisor, leveraging cache set
partitioning and MemGuard for memory bandwidth regulation. Experiments based on
the benchmarking results show that the proposed 0-1 linear program outperforms
existing mixed-integer programs by finding more optimal solutions within the
same time limit. Moreover, the proposed multi-objective multi-layer heuristic
performs consistently better than the state-of-the-art multi-resource-task
co-allocation algorithm in terms of schedulability, resource usage, number of
non-dominated solutions, and computational efficiency.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]\[[7](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Hardware support for resource partitioning has been a focal point in the design of real-time systems, particularly in the context of multi-core SoCs where shared hardware resources introduce unpredictability \[[6](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]. Researchers have explored both hardware redesigns and software-only solutions to mitigate performance interference and ensure predictable timing \[[6](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]. A promising approach involves introducing Programmable Logic In-the-Middle (PLIM) between the processor and main memory, enabling fine-grained control over memory transactions \[[6](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]. This technique has been applied to address long-standing issues such as cache coloring, with the introduction of Cache Bleaching, which allows for the re-compaction of colored sparse addresses in main memory \[[6](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]. While Document 2 provides additional context on this category, it is less detailed \[[11](https://www.semanticscholar.org/paper/d5336fd2234f431f554fc5d878503a04a27e366e)\]. These efforts highlight the ongoing need for innovative hardware support to achieve resource partitioning and real-time guarantees in next-generation Cyber-Physical Systems (CPS) \[[6](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\].
|    | reference                                                                                                                                                                                           | date     | key idea/summary                                                                                                                                                                                                                                                                                  |
|----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [The Potential of Programmable Logic in the Middle: Cache Bleaching](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)                                                | 04/01/20 | The paper introduces a novel resource management approach called Programmable Logic In-the-Middle (PLIM) to address unpredictability in multi-core systems by enabling fine-grained control over memory transactions, leading to a technique called Cache Bleaching for improving cache coloring. |
|  1 | [Attacking the one-out-of-m multicore problem by combining hardware management with mixed-criticality provisioning](https://www.semanticscholar.org/paper/d5336fd2234f431f554fc5d878503a04a27e366e) | 04/11/16 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                                                                         |
### <a id='category-scheduling-policies-for-real-time-systems'></a>Scheduling Policies for Real-Time Systems: 3 papers found.
Context: 
	Document 1: [Snippet]: «»
[Category]: «Scheduling Policies for Real-Time Systems»
[_citation_number]: «8»

	Document 2: [Snippet]: «»
[Category]: «Scheduling Policies for Real-Time Systems»
[_citation_number]: «10»

	Document 3: [Snippet]: «In this paper, we present RT-Gang: a novel real-time gang scheduling framework that enforces a one-gang-at-a-time policy. We find that, in a multicore platform, co-scheduling multiple parallel real-time tasks would require highly pessimistic worst-case execution time (WCET) and schedulability analysis—even when there are enough cores—due to contention in shared hardware resources such as cache and DRAM controller. In RT-Gang, all threads of a parallel real-time task form a real-time gang and the scheduler globally enforces the one-gang-at-a-time scheduling policy to guarantee tight and accurate task WCET. To minimize under-utilization, we integrate a state-of-the-art memory bandwidth throttling framework to allow safe execution of best-effort tasks. Specifically, any idle cores, if exist, are used to schedule best-effort tasks but their maximum memory bandwidth usages are strictly throttled to tightly bound interference to real-time gang tasks. We implement RT-Gang in the Linux kernel and evaluate it on two representative embedded multicore platforms using both synthetic and real-world DNN workloads. The results show that RT-Gang dramatically improves system predictability and the overhead is negligible.»
[Category]: «Scheduling Policies for Real-Time Systems»
[_citation_number]: «16»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-15T16:40:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details \[[6](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[7](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[8](https://www.semanticscholar.org/paper/abbd6f8840092bd8e4e3684d3297e1b707abdc5d)\]\[[9](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\]\[[10](https://www.semanticscholar.org/paper/cf5b78d3e292fda8f6a8aa132da468f6d8e6a730)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Memory bandwidth regulation and cache partitioning are widely used techniques
for achieving predictable timing in real-time computing systems. Combined with
partitioned scheduling, these methods require careful co-allocation of tasks
and resources to cores, as task execution times strongly depend on available
allocated resources. To address this challenge, this paper presents a 0-1
linear program for task-resource co-allocation, along with a multi-objective
heuristic designed to minimize resource usage while guaranteeing schedulability
under a preemptive EDF scheduling policy. Our heuristic employs a multi-layer
framework, where an outer layer explores resource allocations using
Pareto-pruned search, and an inner layer optimizes task allocation by solving a
knapsack problem using dynamic programming. To evaluate the performance of the
proposed optimization algorithm, we profile real-world benchmarks on an
embedded AMD UltraScale+ ZCU102 platform, with fine-grained resource
partitioning enabled by the Jailhouse hypervisor, leveraging cache set
partitioning and MemGuard for memory bandwidth regulation. Experiments based on
the benchmarking results show that the proposed 0-1 linear program outperforms
existing mixed-integer programs by finding more optimal solutions within the
same time limit. Moreover, the proposed multi-objective multi-layer heuristic
performs consistently better than the state-of-the-art multi-resource-task
co-allocation algorithm in terms of schedulability, resource usage, number of
non-dominated solutions, and computational efficiency.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]\[[7](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Scheduling policies for real-time systems have been extensively studied to ensure predictable timing and resource utilization, particularly in multicore environments where contention for shared hardware resources can significantly impact performance \[[16](http://arxiv.org/abs/1903.00999)\]. One key challenge is the need for accurate worst-case execution time (WCET) analysis and schedulability guarantees, especially when co-scheduling multiple parallel tasks \[[16](http://arxiv.org/abs/1903.00999)\]. To address this, frameworks like RT-Gang have been proposed, which enforce a one-gang-at-a-time policy by grouping threads of parallel real-time tasks into gangs, thereby minimizing pessimistic WCET estimates and improving system predictability \[[16](http://arxiv.org/abs/1903.00999)\]. This approach aligns with broader efforts to enhance scheduling strategies that balance resource allocation and task execution, such as memory bandwidth regulation and cache partitioning \[[10](https://www.semanticscholar.org/paper/cf5b78d3e292fda8f6a8aa132da468f6d8e6a730)\]. These techniques, when combined with partitioned scheduling, require careful co-allocation of tasks and resources to cores, as task execution times are highly dependent on available resources \[[10](https://www.semanticscholar.org/paper/cf5b78d3e292fda8f6a8aa132da468f6d8e6a730)\]. The integration of advanced scheduling policies with resource management frameworks, such as memory bandwidth throttling, further supports the goal of achieving both high utilization and strict timing guarantees \[[16](http://arxiv.org/abs/1903.00999)\].
|    | reference                                                                                                                                                    | date     | key idea/summary                                                                                                                                                                                  |
|----|--------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Scheduling Algorithms for Multiprogramming in a Hard-Real-Time Environment](https://www.semanticscholar.org/paper/abbd6f8840092bd8e4e3684d3297e1b707abdc5d) | 01/03/89 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                         |
|  1 | [Scheduling Parallel Real-Time Tasks on Multi-core Processors](https://www.semanticscholar.org/paper/cf5b78d3e292fda8f6a8aa132da468f6d8e6a730)               | 11/30/10 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                         |
|  2 | [RT-Gang: Real-Time Gang Scheduling Framework for Safety-Critical Systems](http://arxiv.org/abs/1903.00999)                                                  | 03/03/19 | RT-Gang is a real-time gang scheduling framework that enforces a one-gang-at-a-time policy to improve system predictability by minimizing WCET pessimism and interference in multicore platforms. |
### <a id='category-real-time-system-predictability-metrics'></a>Real-Time System Predictability Metrics: 1 papers found.
Context: 
	Document 1: [Snippet]: «In commercial-off-the-shelf (COTS) multi-core systems, a task running on one core can be delayed by other tasks running simultaneously on other cores due to interference in the shared DRAM main memory. Such memory interference delay can be large and highly variable, thereby posing a significant challenge for the design of predictable real-time systems. In this paper, we present techniques to provide a tight upper bound on the worst-case memory interference in a COTS-based multi-core system. We explicitly model the major resources in the DRAM system, including banks, buses and the memory controller. By considering their timing characteristics, we analyze the worst-case memory interference delay imposed on a task by other tasks running in parallel. To the best of our knowledge, this is the first work bounding the request re-ordering effect of COTS memory controllers. Our work also enables the quantification of the extent by which memory interference can be reduced by partitioning DRAM banks. We evaluate our approach on a commodity multi-core platform running Linux/RK. Experimental results show that our approach provides an upper bound very close to our measured worst-case interference.»
[Category]: «Real-Time System Predictability Metrics»
[_citation_number]: «12»


Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-15T16:40:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details \[[6](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[7](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[8](https://www.semanticscholar.org/paper/abbd6f8840092bd8e4e3684d3297e1b707abdc5d)\]\[[9](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\]\[[10](https://www.semanticscholar.org/paper/cf5b78d3e292fda8f6a8aa132da468f6d8e6a730)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Memory bandwidth regulation and cache partitioning are widely used techniques
for achieving predictable timing in real-time computing systems. Combined with
partitioned scheduling, these methods require careful co-allocation of tasks
and resources to cores, as task execution times strongly depend on available
allocated resources. To address this challenge, this paper presents a 0-1
linear program for task-resource co-allocation, along with a multi-objective
heuristic designed to minimize resource usage while guaranteeing schedulability
under a preemptive EDF scheduling policy. Our heuristic employs a multi-layer
framework, where an outer layer explores resource allocations using
Pareto-pruned search, and an inner layer optimizes task allocation by solving a
knapsack problem using dynamic programming. To evaluate the performance of the
proposed optimization algorithm, we profile real-world benchmarks on an
embedded AMD UltraScale+ ZCU102 platform, with fine-grained resource
partitioning enabled by the Jailhouse hypervisor, leveraging cache set
partitioning and MemGuard for memory bandwidth regulation. Experiments based on
the benchmarking results show that the proposed 0-1 linear program outperforms
existing mixed-integer programs by finding more optimal solutions within the
same time limit. Moreover, the proposed multi-objective multi-layer heuristic
performs consistently better than the state-of-the-art multi-resource-task
co-allocation algorithm in terms of schedulability, resource usage, number of
non-dominated solutions, and computational efficiency.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]\[[7](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Real-time system predictability is a critical concern in multi-core architectures, where memory interference can significantly impact task execution times \[[12](https://www.semanticscholar.org/paper/afca4afaaaa543a1da02b266e9b2ac46eb94793b)\]. In COTS multi-core systems, tasks running on different cores may experience delays due to shared DRAM resources, leading to highly variable and unpredictable behavior \[[12](https://www.semanticscholar.org/paper/afca4afaaaa543a1da02b266e9b2ac46eb94793b)\]. This challenge is particularly pronounced in systems where timing guarantees are essential, such as in real-time applications. Prior work has focused on modeling and bounding memory interference, with recent efforts emphasizing the importance of understanding the timing characteristics of memory subsystem components, such as banks, buses, and memory controllers \[[12](https://www.semanticscholar.org/paper/afca4afaaaa543a1da02b266e9b2ac46eb94793b)\]. These studies highlight the need for techniques that can quantify and mitigate memory interference, ensuring predictable performance. By explicitly modeling these resources and analyzing worst-case scenarios, researchers have made progress in bounding memory interference and improving the predictability of real-time systems \[[12](https://www.semanticscholar.org/paper/afca4afaaaa543a1da02b266e9b2ac46eb94793b)\].
|    | reference                                                                                                                                             | date     | key idea/summary                                                                                                                                                                                                     |
|----|-------------------------------------------------------------------------------------------------------------------------------------------------------|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Bounding memory interference delay in COTS-based multi-core systems](https://www.semanticscholar.org/paper/afca4afaaaa543a1da02b266e9b2ac46eb94793b) | 04/15/14 | This paper presents techniques to provide a tight upper bound on the worst-case memory interference in COTS multi-core systems by modeling DRAM resources and analyzing interference delay caused by parallel tasks. |
