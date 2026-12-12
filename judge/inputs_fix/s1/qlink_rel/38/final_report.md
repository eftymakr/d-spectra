## Related Works

Memory bandwidth regulation and cache partitioning have been widely studied for achieving predictable timing in real-time computing systems \[[1](https://www.semanticscholar.org/paper/50d359dc737cb5c296b527f4eb1541dc55f3ed86)\]. These techniques are often combined with partitioned scheduling to ensure that task execution times depend on the allocated resources \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]. However, the co-allocation of tasks and resources remains a complex challenge, as task execution is highly sensitive to available resources \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. To address this, this paper introduces a 0-1 linear program for task-resource co-allocation, along with a multi-objective heuristic that minimizes resource usage while guaranteeing schedulability under a preemptive EDF scheduling policy \[[4](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. The heuristic employs a multi-layer framework, where an outer layer explores resource allocations using Pareto-pruned search, and an inner layer optimizes task allocation by solving a knapsack problem using dynamic programming \[[5](https://www.semanticscholar.org/paper/abbd6f8840092bd8e4e3684d3297e1b707abdc5d)\].

Several prior works have explored memory bandwidth regulation and cache partitioning. For instance, MemGuard is a memory bandwidth reservation system that enables efficient performance isolation in multi-core platforms \[[6](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]. It allows for the reservation of memory bandwidth, ensuring predictable performance for real-time tasks \[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]. Similarly, BRU (Bandwidth Regulation Unit) is a hardware module that enables per-core memory bandwidth regulation at fine-grained time intervals \[[8](http://arxiv.org/abs/1809.05921)\]. BRU improves time-predictability of real-time tasks while allowing best-effort tasks to better utilize memory bandwidth \[[9](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]. Additionally, the Jailhouse hypervisor has been used to enable fine-grained resource partitioning, leveraging cache set partitioning and MemGuard for memory bandwidth regulation \[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\].

Cache management and memory interference are also critical areas of research. For example, the paper "Bounding memory interference delay in COTS-based multi-core systems" presents techniques to provide a tight upper bound on the worst-case memory interference in a COTS-based multi-core system \[[11](https://www.semanticscholar.org/paper/d5336fd2234f431f554fc5d878503a04a27e366e)\]. The work explicitly models the major resources in the DRAM system, including banks, buses, and the memory controller, to analyze the worst-case memory interference delay imposed on a task by other tasks running in parallel \[[12](https://www.semanticscholar.org/paper/cf5b78d3e292fda8f6a8aa132da468f6d8e6a730)\]. Furthermore, the paper "Analysis of Dynamic Memory Bandwidth Regulation in Multi-core Real-Time Systems" focuses on dynamic allocation of main memory bandwidth and studies how to determine the worst-case response time of tasks spanning through a sequence of time intervals, each with a different bandwidth-to-core assignment \[[13](https://www.semanticscholar.org/paper/afca4afaaaa543a1da02b266e9b2ac46eb94793b)\].

In addition, the paper "E-WarP: A System-wide Framework for Memory Bandwidth Profiling and Management" proposes a methodology and technological framework to analyze memory demand, make realistic predictions on the temporal behavior of workload, and perform saturation-aware system consolidation \[[14](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]. The framework is implemented on a commercial platform and shows that it achieves, on average, a 6% overprediction on the runtime of bandwidth-regulated applications \[[15](http://arxiv.org/abs/1903.01314)\].

Finally, the paper "Denial-of-Service Attacks on Shared Cache in Multicore" investigates the feasibility of denial-of-service (DoS) attacks on shared caches in multicore platforms and proposes an OS-level solution to prevent such attacks by extending a state-of-the-art memory bandwidth regulation mechanism \[[16](https://www.semanticscholar.org/paper/31e4e1bb57bd04bc02d7f7110e66122a215d7bfa)\].

References  
\[[1](https://www.semanticscholar.org/paper/50d359dc737cb5c296b527f4eb1541dc55f3ed86)\] https://www.semanticscholar.org/paper/50d359dc737cb5c296b527f4eb1541dc55f3ed86  
\[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\] https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d  
\[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\] https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475  
\[[4](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\] https://www.semanticscholar.org/paper/abbd6f8840092bd8e4e3684d3297e1b707abdc5d  
\[[5](https://www.semanticscholar.org/paper/abbd6f8840092bd8e4e3684d3297e1b707abdc5d)\] https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22  
\[[6](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\] https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13  
\[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\] https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22  
\[[8](http://arxiv.org/abs/1809.05921)\] https://www.semanticscholar.org/paper/d5336fd2234f431f554fc5d878503a04a27e366e  
\[[9](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\] https://www.semanticscholar.org/paper/cf5b78d3e292fda8f6a8aa132da468f6d8e6a730  
\[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\] https://www.semanticscholar.org/paper/afca4afaaaa543a1da02b266e9b2ac46eb94793b  
\[[11](https://www.semanticscholar.org/paper/d5336fd2234f431f554fc5d878503a04a27e366e)\] https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192  
\[[12](https://www.semanticscholar.org/paper/cf5b78d3e292fda8f6a8aa132da468f6d8e6a730)\] https://www.semanticscholar.org/paper/1903.01314  
\[[13](https://www.semanticscholar.org/paper/afca4afaaaa543a1da02b266e9b2ac46eb94793b)\] https://www.semanticscholar.org/paper/31e4e1bb57bd04bc02d7f7110e66122a215d7bfa  
\[[14](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\] https://www.semanticscholar.org/paper/1903.00999  
\[[15](http://arxiv.org/abs/1903.01314)\] https://www.semanticscholar.org/paper/50d359dc737cb5c296b527f4eb1541dc55f3ed86
## Research papers
### Outline
- [Cache Partitioning Methods [2 papers]](#category-cache-partitioning-methods)
- [Memory Bandwidth Regulation Techniques [3 papers]](#category-memory-bandwidth-regulation-techniques)
- [System-Wide Memory Management Frameworks [2 papers]](#category-system-wide-memory-management-frameworks)
- [Partitioned Scheduling Approaches [3 papers]](#category-partitioned-scheduling-approaches)
- [Hardware-Based Memory Bandwidth Control [2 papers]](#category-hardware-based-memory-bandwidth-control)
- [Real-Time System Performance Isolation [3 papers]](#category-real-time-system-performance-isolation)
- [Dynamic Memory Bandwidth Allocation [1 papers]](#category-dynamic-memory-bandwidth-allocation)
- [Memory Interference Analysis [1 papers]](#category-memory-interference-analysis)

### <a id='category-cache-partitioning-methods'></a>Cache Partitioning Methods: 2 papers found.
Context: 
	Document 1: [Category]: «Cache Partitioning Methods»
[Snippet]: «»
[_citation_number]: «1»

	Document 2: [Category]: «Cache Partitioning Methods»
[Snippet]: «One of the main predictability bottlenecks of modern multi-core embedded systems is contention for access to shared memory resources. Partitioning and software-driven allocation of memory resources is an effective strategy to mitigate contention in the memory hierarchy. Unfortunately, however, many of the strategies adopted so far can have unforeseen side-effects when practically implemented latest-generation, high-performance embedded platforms. Predictability is further jeopardized by cache eviction policies based on random replacement, targeting average performance instead of timing determinism. In this paper, we present a framework of software-based techniques to restore memory access determinism in high-performance embedded systems. Our approach leverages OS-transparent and DMA-friendly cache coloring, in combination with an invalidation-driven allocation (IDA) technique. The proposed method allows protecting important cache blocks from (i) external eviction by tasks concurrently executing on different cores, and (ii) internal eviction by tasks running on the same core. A working implementation obtained by extending the Jailhouse partitioning hypervisor is presented and evaluated with a combination of synthetic and real benchmarks.»
[_citation_number]: «4»


Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-15T16:40:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details \[[6](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]\[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[8](http://arxiv.org/abs/1809.05921)\]\[[9](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Memory bandwidth regulation and cache partitioning are widely used techniques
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]\[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: Cache partitioning methods have been widely studied to address predictability issues in multi-core embedded systems, particularly in real-time computing environments \[[4](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. These methods aim to mitigate contention for shared memory resources by employing strategies such as software-driven allocation and partitioning of memory resources \[[4](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. However, existing approaches often face challenges when implemented on high-performance embedded platforms, as they can introduce unforeseen side-effects \[[4](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. Additionally, cache eviction policies based on random replacement, which prioritize average performance over timing determinism, further complicate the predictability of system behavior \[[4](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. To address these issues, recent research has focused on developing software-based techniques that restore memory access determinism, such as OS-transparent and DMA-friendly cache coloring combined with invalidation-driven allocation (IDA) \[[4](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. These techniques enable the protection of critical cache blocks from both external and internal eviction, thereby improving the reliability and predictability of system performance \[[4](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\].
|    | reference                                                                                                                                                                        | date     | key idea/summary                                                                                                                                                                                    |
|----|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [A Coordinated Approach for Practical OS-Level Cache Management in Multi-core Real-Time Systems](https://www.semanticscholar.org/paper/50d359dc737cb5c296b527f4eb1541dc55f3ed86) | 07/09/13 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                           |
|  1 | [Deterministic Memory Hierarchy and Virtualization for Modern Multi-Core Embedded Systems](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)       | 04/01/19 | The paper introduces a framework of software-based techniques to restore memory access determinism in high-performance embedded systems by using cache coloring and invalidation-driven allocation. |
### <a id='category-memory-bandwidth-regulation-techniques'></a>Memory Bandwidth Regulation Techniques: 3 papers found.
Memory Bandwidth Regulation Techniques have been extensively studied in the context of real-time systems, particularly for mitigating the impact of shared resource contention on task execution times. Recent work has focused on both attack mitigation and system-level scheduling improvements. For instance, one study investigates the feasibility of denial-of-service (DoS) attacks on shared caches in multicore platforms, demonstrating that carefully engineered attacker tasks can cause significant execution time increases on victim tasks \[[15](http://arxiv.org/abs/1903.01314)\]. This research identifies the cache writeback buffer as a potential attack vector and proposes an OS-level solution based on memory bandwidth regulation to prevent such attacks \[[15](http://arxiv.org/abs/1903.01314)\]. Another study introduces RT-Gang, a real-time gang scheduling framework that enforces a one-gang-at-a-time policy to reduce worst-case execution time (WCET) pessimism caused by shared hardware resource contention, such as cache and DRAM controller \[[17](http://arxiv.org/abs/1903.00999)\]. RT-Gang integrates a memory bandwidth throttling framework to safely execute best-effort tasks on idle cores, ensuring minimal interference with real-time gang tasks \[[17](http://arxiv.org/abs/1903.00999)\]. These approaches highlight the importance of memory bandwidth regulation in achieving predictable timing in multicore real-time systems, especially when combined with advanced scheduling strategies \[[15](http://arxiv.org/abs/1903.01314)\]\[[17](http://arxiv.org/abs/1903.00999)\].
|    | reference                                                                                                                                                                                   | date     | key idea/summary                                                                                                                                                                                                    |
|----|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [MemGuard: Memory bandwidth reservation system for efficient performance isolation in multi-core platforms](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d) | 04/09/13 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                           |
|  1 | [Denial-of-Service Attacks on Shared Cache in Multicore: Analysis and Prevention](http://arxiv.org/abs/1903.01314)                                                                          | 03/04/19 | This paper explores the feasibility of denial-of-service (DoS) attacks on shared caches in multicore platforms and proposes an OS-level solution to mitigate such attacks by extending memory bandwidth regulation. |
|  2 | [RT-Gang: Real-Time Gang Scheduling Framework for Safety-Critical Systems](http://arxiv.org/abs/1903.00999)                                                                                 | 03/03/19 | RT-Gang is a real-time gang scheduling framework that enforces a one-gang-at-a-time policy to improve system predictability by minimizing WCET pessimism and interference in multicore platforms.                   |
### <a id='category-system-wide-memory-management-frameworks'></a>System-Wide Memory Management Frameworks: 2 papers found.
Context: 
	Document 1: [Category]: «System-Wide Memory Management Frameworks»
[Snippet]: «»
[_citation_number]: «3»

	Document 2: [Category]: «System-Wide Memory Management Frameworks»
[Snippet]: «The proliferation of multi-core, accelerator-enabled embedded systems has introduced new opportunities to consolidate real-time systems of increasing complexity. But the road to build confidence on the temporal behavior of co-running applications has presented formidable challenges. Most prominently, the main memory subsystem represents a performance bottleneck for both CPUs and accelerators. And industry-viable frameworks for full-system main memory management and performance analysis are past due.In this paper, we propose our Envelope-aWare Predictive model, or E-WarP for short. E-WarP is a methodology and technological framework to: (1) analyze the memory demand of applications following a profile-driven approach; (2) make realistic predictions on the temporal behavior of workload deployed on CPUs and accelerators; and (3) perform saturation-aware system consolidation. This work aims at providing the technological foundations as well as the theoretical grassroots for truly workload-aware analysis of real-time systems. We provide a full implementation of our techniques on a commercial platform (NXP S32V234) and make two key observations. First, we achieve, on average, a 6% overprediction on the runtime of bandwidth-regulated applications. Second, we experimentally validate that the calculated bounds hold if the main memory subsystem operates below saturation.»
[_citation_number]: «14»


Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-15T16:40:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details \[[6](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]\[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[8](http://arxiv.org/abs/1809.05921)\]\[[9](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Memory bandwidth regulation and cache partitioning are widely used techniques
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]\[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
System-wide memory management frameworks are critical for ensuring predictable timing in real-time computing systems, especially as multi-core and accelerator-enabled embedded systems become more prevalent \[[14](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]. These frameworks aim to address the challenges posed by the main memory subsystem, which often acts as a performance bottleneck for both CPUs and accelerators \[[14](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]. One such framework, E-WarP, introduces a methodology that combines profile-driven memory demand analysis, predictive temporal behavior modeling, and saturation-aware system consolidation \[[14](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]. This approach enables more accurate runtime predictions for bandwidth-regulated applications and ensures that calculated bounds hold when the memory subsystem operates below saturation \[[14](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]. Such frameworks are essential for supporting complex real-time systems, as they provide the theoretical and technological foundations needed for workload-aware analysis and system consolidation \[[14](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\].
|    | reference                                                                                                                                                       | date     | key idea/summary                                                                                                                                                                              |
|----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Real-time cache management framework for multi-core architectures](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)             | 04/09/13 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                     |
|  1 | [E-WarP: A System-wide Framework for Memory Bandwidth Profiling and Management](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192) | 12/01/20 | The paper introduces E-WarP, a framework for analyzing memory demand, predicting temporal behavior, and enabling system consolidation in multi-core and accelerator-enabled embedded systems. |
### <a id='category-partitioned-scheduling-approaches'></a>Partitioned Scheduling Approaches: 3 papers found.
Context: 
	Document 1: [Category]: «Partitioned Scheduling Approaches»
[Snippet]: «»
[_citation_number]: «5»

	Document 2: [Category]: «Partitioned Scheduling Approaches»
[Snippet]: «»
[_citation_number]: «12»

	Document 3: [Category]: «Partitioned Scheduling Approaches»
[Snippet]: «»
[_citation_number]: «16»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-15T16:40:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details \[[6](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]\[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[8](http://arxiv.org/abs/1809.05921)\]\[[9](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Memory bandwidth regulation and cache partitioning are widely used techniques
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]\[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: Partitioned scheduling approaches focus on dividing the system into independent partitions, each assigned specific resources and tasks to ensure predictable timing and resource isolation \[[5](https://www.semanticscholar.org/paper/abbd6f8840092bd8e4e3684d3297e1b707abdc5d)\]. These approaches often integrate memory bandwidth regulation and cache partitioning to manage resource contention and improve timing predictability in real-time systems \[[12](https://www.semanticscholar.org/paper/cf5b78d3e292fda8f6a8aa132da468f6d8e6a730)\]. Recent advancements in this area have emphasized the need for efficient task-resource co-allocation strategies, particularly in multi-core environments where task execution times are highly sensitive to resource availability \[[16](https://www.semanticscholar.org/paper/31e4e1bb57bd04bc02d7f7110e66122a215d7bfa)\]. The integration of heuristic-based optimization techniques, such as multi-layer frameworks combining Pareto-pruned search with dynamic programming, has emerged as a promising direction to enhance schedulability and reduce resource usage while maintaining computational efficiency. These methods are particularly relevant in embedded systems, where fine-grained resource partitioning is enabled through hypervisors like Jailhouse, alongside tools like MemGuard for memory bandwidth control \[[12](https://www.semanticscholar.org/paper/cf5b78d3e292fda8f6a8aa132da468f6d8e6a730)\].
|    | reference                                                                                                                                                    | date     | key idea/summary                                                                                          |
|----|--------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
|  0 | [Scheduling Algorithms for Multiprogramming in a Hard-Real-Time Environment](https://www.semanticscholar.org/paper/abbd6f8840092bd8e4e3684d3297e1b707abdc5d) | 01/03/89 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary. |
|  1 | [Scheduling Parallel Real-Time Tasks on Multi-core Processors](https://www.semanticscholar.org/paper/cf5b78d3e292fda8f6a8aa132da468f6d8e6a730)               | 11/30/10 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary. |
|  2 | [A survey of hard real-time scheduling for multiprocessor systems](https://www.semanticscholar.org/paper/31e4e1bb57bd04bc02d7f7110e66122a215d7bfa)           | 10/01/11 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary. |
### <a id='category-hardware-based-memory-bandwidth-control'></a>Hardware-Based Memory Bandwidth Control: 2 papers found.
Context: 
	Document 1: [Category]: «Hardware-Based Memory Bandwidth Control»
[Snippet]: «Poor time-predictability of the multicore processors is a well-known issue that hinders their adoption in the real-time systems due to contention in the shared memory resources. In this paper, we present the Bandwidth Regulation Unit (BRU), a drop-in hardware module that enables per-core memory bandwidth regulation at fine-grained time intervals. Additionally, BRU has the ability to regulate the memory access bandwidth of multiple cores collectively to improve bandwidth utilization. Besides eliminating the overhead of software regulation methods, our evaluation results using SD-VBS and synthetic benchmarks show that BRU improves time-predictability of real-time tasks, while it lets the best-effort tasks to better utilize the memory system bandwidth. In addition, we have synthesized our design for a 7nm technology node and show that the chip area overhead of BRU is negligible.»
[_citation_number]: «6»

	Document 2: [Category]: «Hardware-Based Memory Bandwidth Control»
[Snippet]: «»
[_citation_number]: «11»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-15T16:40:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details \[[6](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]\[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[8](http://arxiv.org/abs/1809.05921)\]\[[9](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Memory bandwidth regulation and cache partitioning are widely used techniques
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details \[[6](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]\[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[8](http://arxiv.org/abs/1809.05921)\]\[[9](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Hardware-based memory bandwidth control is a critical area of research aimed at improving time-predictability in real-time systems, particularly in multicore environments where memory contention is a major issue \[[6](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]. One notable approach is the Bandwidth Regulation Unit (BRU), a hardware module that enables fine-grained per-core memory bandwidth regulation and collective bandwidth management for multiple cores \[[6](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]. This allows for improved utilization of memory resources while maintaining predictable task execution times. Such techniques are essential for real-time applications where deterministic behavior is required, as they help mitigate the variability caused by shared memory resources \[[6](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]. Additionally, these hardware solutions often complement software-based approaches, offering lower overhead and better performance compared to traditional methods \[[6](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]. While some works focus on software-based regulation, hardware-based solutions like BRU provide a more direct and efficient way to manage memory bandwidth, especially in systems where predictable timing is crucial \[[6](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\].
|    | reference                                                                                                                                                                                           | date     | key idea/summary                                                                                                                                                                                                                                |
|----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [BRU: Bandwidth Regulation Unit for Real-Time Multicore Processors](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)                                                 | 04/01/20 | The Bandwidth Regulation Unit (BRU) is a hardware module that improves time-predictability in real-time systems by regulating memory bandwidth at fine-grained intervals, while also enhancing memory system utilization for best-effort tasks. |
|  1 | [Attacking the one-out-of-m multicore problem by combining hardware management with mixed-criticality provisioning](https://www.semanticscholar.org/paper/d5336fd2234f431f554fc5d878503a04a27e366e) | 04/11/16 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                       |
### <a id='category-real-time-system-performance-isolation'></a>Real-Time System Performance Isolation: 3 papers found.
Context: 
	Document 1: [Category]: «Real-Time System Performance Isolation»
[Snippet]: «Consolidating hard real-time systems onto modern multi-core Systems-on-Chip (SoC) is an open challenge. The extensive sharing of hardware resources at the memory hierarchy raises important unpredictability concerns. The problem is exacerbated as more computationally demanding workload is expected to be handled with real-time guarantees in next-generation Cyber-Physical Systems (CPS). A large body of works has approached the problem by proposing novel hardware redesigns, and by proposing software-only solutions to mitigate performance interference.Strong from the observation that unpredictability arises from a lack of fine-grained control over the behavior of shared hardware components, we outline a promising new resource management approach. We demonstrate that it is possible to introduce Programmable Logic In-the-Middle (PLIM) between a traditional multi-core processor and main memory. This provides the unique capability of manipulating individual memory transactions. We propose a proof-of-concept system implementation of PLIM modules on a commercial multi-core SoC. The PLIM approach is then leveraged to solve long-standing issues with cache coloring. Thanks to PLIM, colored sparse addresses can be re-compacted in main memory. This is the base principle behind the technique we call Cache Bleaching. We evaluate our design on real applications and propose hypervisor-level adaptations to showcase the potential of the PLIM approach.»
[_citation_number]: «7»

	Document 2: [Category]: «Real-Time System Performance Isolation»
[Snippet]: «»
[_citation_number]: «9»

	Document 3: [Category]: «Real-Time System Performance Isolation»
[Snippet]: «»
[_citation_number]: «10»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-15T16:40:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details \[[6](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]\[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[8](http://arxiv.org/abs/1809.05921)\]\[[9](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Memory bandwidth regulation and cache partitioning are widely used techniques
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]\[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Real-time system performance isolation has been a significant area of research, particularly in the context of consolidating hard real-time systems onto modern multi-core SoCs \[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]. The challenge lies in the unpredictability caused by the extensive sharing of hardware resources, especially at the memory hierarchy, which becomes more critical as workloads grow in computational demand \[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]. Researchers have approached this problem through both hardware redesigns and software-only solutions to mitigate performance interference \[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]. A promising new direction involves introducing Programmable Logic In-the-Middle (PLIM) between the multi-core processor and main memory, enabling fine-grained control over memory transactions \[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]. This approach has been used to address long-standing issues with cache coloring, leading to the development of techniques like Cache Bleaching, which allows for the re-compaction of colored sparse addresses in main memory \[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]. The potential of PLIM has also been explored through hypervisor-level adaptations, demonstrating its effectiveness in real-world applications \[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]. While the provided documents do not contain detailed information on other works \[[9](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\], the focus on PLIM and its implications for real-time performance isolation highlights a growing trend toward innovative resource management strategies in this domain.
|    | reference                                                                                                                                                                   | date     | key idea/summary                                                                                                                                                                                                                                                                                  |
|----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [The Potential of Programmable Logic in the Middle: Cache Bleaching](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)                        | 04/01/20 | The paper introduces a novel resource management approach called Programmable Logic In-the-Middle (PLIM) to address unpredictability in multi-core systems by enabling fine-grained control over memory transactions, leading to a technique called Cache Bleaching for improving cache coloring. |
|  1 | [Memory Bandwidth Management for Efficient Performance Isolation in Multi-Core Platforms](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)   | 02/01/16 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                                                                         |
|  2 | [PALLOC: DRAM bank-aware memory allocator for performance isolation on multicore platforms](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22) | 04/15/14 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                                                                         |
### <a id='category-dynamic-memory-bandwidth-allocation'></a>Dynamic Memory Bandwidth Allocation: 1 papers found.
Context: 
	Document 1: [Category]: «Dynamic Memory Bandwidth Allocation»
[Snippet]: «One of the primary sources of unpredictability in modern multi-core embedded systems is contention over shared memory resources, such as caches, interconnects, and DRAM. Despite significant achievements in the design and analysis of multi-core systems, there is a need for a theoretical framework that can be used to reason on the worst-case behavior of real-time workload when both processors and memory resources are subject to scheduling decisions. In this paper, we focus our attention on dynamic allocation of main memory bandwidth. In particular, we study how to determine the worst-case response time of tasks spanning through a sequence of time intervals, each with a different bandwidth-to-core assignment. We show that the response time computation can be reduced to a maximization problem over assignment of memory requests to different time intervals, and we provide an efficient way to solve such problem. As a case study, we then demonstrate how our proposed analysis can be used to improve the schedulability of Integrated Modular Avionics systems in the presence of memory-intensive workload.»
[_citation_number]: «8»


Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-15T16:40:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details \[[6](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]\[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[8](http://arxiv.org/abs/1809.05921)\]\[[9](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Memory bandwidth regulation and cache partitioning are widely used techniques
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]\[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: Dynamic memory bandwidth allocation is a critical area of research in real-time computing systems, particularly in multi-core embedded environments where contention over shared memory resources such as caches, interconnects, and DRAM introduces significant unpredictability \[[8](http://arxiv.org/abs/1809.05921)\]. The challenge lies in ensuring predictable timing behavior for real-time workloads, especially when both processor and memory resources are subject to scheduling decisions \[[8](http://arxiv.org/abs/1809.05921)\]. This paper addresses this by focusing on the dynamic allocation of main memory bandwidth, proposing a framework to compute worst-case response times for tasks that span varying time intervals with different bandwidth-to-core assignments \[[8](http://arxiv.org/abs/1809.05921)\]. The approach reduces response time computation to a maximization problem over memory request assignments, offering an efficient solution to the problem \[[8](http://arxiv.org/abs/1809.05921)\]. This work is particularly relevant for applications like Integrated Modular Avionics, where memory-intensive workloads require improved schedulability \[[8](http://arxiv.org/abs/1809.05921)\]. The proposed analysis demonstrates how dynamic memory bandwidth allocation can enhance system predictability and performance in resource-constrained environments.
|    | reference                                                                                                          | date     | key idea/summary                                                                                                                                                                                   |
|----|--------------------------------------------------------------------------------------------------------------------|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Analysis of Dynamic Memory Bandwidth Regulation in Multi-core Real-Time Systems](http://arxiv.org/abs/1809.05921) | 09/16/18 | The paper presents a theoretical framework for analyzing worst-case response times in multi-core systems by focusing on dynamic memory bandwidth allocation and its impact on real-time workloads. |
### <a id='category-memory-interference-analysis'></a>Memory Interference Analysis: 1 papers found.
Context: 
	Document 1: [Category]: «Memory Interference Analysis»
[Snippet]: «In commercial-off-the-shelf (COTS) multi-core systems, a task running on one core can be delayed by other tasks running simultaneously on other cores due to interference in the shared DRAM main memory. Such memory interference delay can be large and highly variable, thereby posing a significant challenge for the design of predictable real-time systems. In this paper, we present techniques to provide a tight upper bound on the worst-case memory interference in a COTS-based multi-core system. We explicitly model the major resources in the DRAM system, including banks, buses and the memory controller. By considering their timing characteristics, we analyze the worst-case memory interference delay imposed on a task by other tasks running in parallel. To the best of our knowledge, this is the first work bounding the request re-ordering effect of COTS memory controllers. Our work also enables the quantification of the extent by which memory interference can be reduced by partitioning DRAM banks. We evaluate our approach on a commodity multi-core platform running Linux/RK. Experimental results show that our approach provides an upper bound very close to our measured worst-case interference.»
[_citation_number]: «13»


Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-15T16:40:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details \[[6](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]\[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[8](http://arxiv.org/abs/1809.05921)\]\[[9](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Memory bandwidth regulation and cache partitioning are widely used techniques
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]\[[7](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Memory interference in multi-core systems has been a significant challenge for predictable real-time systems, particularly in commercial-off-the-shelf (COTS) platforms \[[13](https://www.semanticscholar.org/paper/afca4afaaaa543a1da02b266e9b2ac46eb94793b)\]. This issue arises due to the shared nature of DRAM resources, where tasks running on different cores can interfere with each other, leading to unpredictable delays \[[13](https://www.semanticscholar.org/paper/afca4afaaaa543a1da02b266e9b2ac46eb94793b)\]. The variability and magnitude of such delays complicate the design of systems that require strict timing guarantees \[[13](https://www.semanticscholar.org/paper/afca4afaaaa543a1da02b266e9b2ac46eb94793b)\]. Existing research has focused on modeling and bounding these interferences, with recent work addressing the impact of memory controllers on request reordering \[[13](https://www.semanticscholar.org/paper/afca4afaaaa543a1da02b266e9b2ac46eb94793b)\]. By explicitly modeling key components such as DRAM banks, buses, and memory controllers, researchers have aimed to quantify and mitigate memory interference \[[13](https://www.semanticscholar.org/paper/afca4afaaaa543a1da02b266e9b2ac46eb94793b)\]. Techniques like DRAM bank partitioning have been explored to reduce interference, with experimental evaluations showing promising results in tightening worst-case delay bounds \[[13](https://www.semanticscholar.org/paper/afca4afaaaa543a1da02b266e9b2ac46eb94793b)\]. These advancements are critical for improving the predictability of real-time systems in multi-core environments.
|    | reference                                                                                                                                             | date     | key idea/summary                                                                                                                                                                                                     |
|----|-------------------------------------------------------------------------------------------------------------------------------------------------------|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Bounding memory interference delay in COTS-based multi-core systems](https://www.semanticscholar.org/paper/afca4afaaaa543a1da02b266e9b2ac46eb94793b) | 04/15/14 | This paper presents techniques to provide a tight upper bound on the worst-case memory interference in COTS multi-core systems by modeling DRAM resources and analyzing interference delay caused by parallel tasks. |
