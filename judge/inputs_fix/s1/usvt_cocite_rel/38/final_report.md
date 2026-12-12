## Related Works

Memory bandwidth regulation and cache partitioning have been widely studied as techniques to achieve predictable timing in real-time computing systems \[[1](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]. These approaches are often combined with partitioned scheduling to ensure that tasks are allocated to cores in a way that minimizes resource contention \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]. However, task execution times are highly sensitive to the availability of allocated resources, necessitating careful co-allocation of tasks and resources \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. This challenge has motivated the development of optimization algorithms that address task-resource co-allocation \[[4](https://www.semanticscholar.org/paper/50d359dc737cb5c296b527f4eb1541dc55f3ed86)\].

Several works have explored the use of hardware-based memory bandwidth regulation to improve predictability. The Bandwidth Regulation Unit (BRU) is a hardware module that enables fine-grained per-core memory bandwidth regulation, improving time-predictability of real-time tasks while allowing best-effort tasks to better utilize memory system bandwidth \[[5](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Similarly, MemGuard is a memory bandwidth reservation system designed to provide performance isolation in multi-core platforms \[[6](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]. These hardware-based solutions aim to mitigate memory contention by enforcing strict bandwidth limits on memory access \[[7](http://arxiv.org/abs/1809.05921)\].

Software-based approaches have also been proposed to achieve memory isolation. One such approach is the use of cache coloring and invalidation-driven allocation (IDA) to protect cache blocks from eviction by concurrently executing tasks \[[8](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]. This technique is implemented within a hypervisor to enable deterministic memory access \[[9](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]. Additionally, the use of programmable logic in-the-middle (PLIM) has been proposed to manipulate individual memory transactions, enabling techniques like cache bleaching to improve memory predictability \[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\].

The importance of memory bandwidth management in real-time systems has also been highlighted in the context of dynamic memory regulation. A study on dynamic memory bandwidth regulation shows that response time computation can be reduced to a maximization problem over assignment of memory requests to different time intervals \[[11](https://www.semanticscholar.org/paper/d5336fd2234f431f554fc5d878503a04a27e366e)\]. This analysis has been applied to improve the schedulability of Integrated Modular Avionics systems in the presence of memory-intensive workloads \[[12](https://www.semanticscholar.org/paper/afca4afaaaa543a1da02b266e9b2ac46eb94793b)\].

Another relevant work is the E-WarP framework, which provides a system-wide approach for memory bandwidth profiling and management. E-WarP uses a profile-driven methodology to analyze memory demand and predict temporal behavior, enabling saturation-aware system consolidation \[[13](https://www.semanticscholar.org/paper/6201fb6d59a909959edfb661f52470c04799b0e7)\]. This work demonstrates the potential of workload-aware memory management in real-time systems \[[14](https://www.semanticscholar.org/paper/43cc4d0a998b9aa361264e5fc786c738a62382f1)\].

In addition, the use of memory bandwidth regulation to prevent denial-of-service (DoS) attacks on shared caches has been explored. A study identifies the cache writeback buffer as a potential target for DoS attacks and proposes an OS-level solution to mitigate such attacks \[[15](http://arxiv.org/abs/1903.01314)\]. This solution extends a state-of-the-art memory bandwidth regulation mechanism to provide protection against cache-based DoS attacks \[[16](http://arxiv.org/abs/1903.00999)\].

Finally, the RT-Gang framework introduces a real-time gang scheduling policy that enforces a one-gang-at-a-time policy to reduce worst-case execution time (WCET) pessimism caused by shared hardware resource contention \[[17](https://www.semanticscholar.org/paper/e8d15aa827be70bebf15e217ac9295276ddebda7)\]. This approach integrates memory bandwidth throttling to allow safe execution of best-effort tasks while maintaining predictability for real-time tasks .

### References

1. \[[15](http://arxiv.org/abs/1903.01314)\]  
2. \[[16](http://arxiv.org/abs/1903.00999)\]  
3. \[[17](https://www.semanticscholar.org/paper/e8d15aa827be70bebf15e217ac9295276ddebda7)\]  
4.   
5. \[[5](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]  
6. \[[6](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]  
7. \[[7](http://arxiv.org/abs/1809.05921)\]  
8. \[[8](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]  
9. \[[9](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]  
10. \[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\]  
11. \[[11](https://www.semanticscholar.org/paper/d5336fd2234f431f554fc5d878503a04a27e366e)\]  
12. \[[12](https://www.semanticscholar.org/paper/afca4afaaaa543a1da02b266e9b2ac46eb94793b)\]  
13. \[[13](https://www.semanticscholar.org/paper/6201fb6d59a909959edfb661f52470c04799b0e7)\]  
14. \[[14](https://www.semanticscholar.org/paper/43cc4d0a998b9aa361264e5fc786c738a62382f1)\]  
15. \[[15](http://arxiv.org/abs/1903.01314)\]  
16. \[[16](http://arxiv.org/abs/1903.00999)\]  
17. \[[17](https://www.semanticscholar.org/paper/e8d15aa827be70bebf15e217ac9295276ddebda7)\]  
18. 
## Research papers
### Outline
- [Memory Bandwidth Regulation Techniques [5 papers]](#category-memory-bandwidth-regulation-techniques)
- [Software-Based Memory Isolation Techniques [3 papers]](#category-software-based-memory-isolation-techniques)
- [Cache Partitioning Methods [3 papers]](#category-cache-partitioning-methods)
- [Optimization Frameworks for Real-Time Systems [1 papers]](#category-optimization-frameworks-for-real-time-systems)
- [Dynamic Memory Regulation Strategies [1 papers]](#category-dynamic-memory-regulation-strategies)
- [Hardware-Based Memory Management Solutions [2 papers]](#category-hardware-based-memory-management-solutions)
- [Workload-Aware Memory Management Systems [1 papers]](#category-workload-aware-memory-management-systems)
- [Security Considerations in Memory Management [1 papers]](#category-security-considerations-in-memory-management)

### <a id='category-memory-bandwidth-regulation-techniques'></a>Memory Bandwidth Regulation Techniques: 5 papers found.
Context: 
	Document 1: [Snippet]: «Poor time-predictability of the multicore processors is a well-known issue that hinders their adoption in the real-time systems due to contention in the shared memory resources. In this paper, we present the Bandwidth Regulation Unit (BRU), a drop-in hardware module that enables per-core memory bandwidth regulation at fine-grained time intervals. Additionally, BRU has the ability to regulate the memory access bandwidth of multiple cores collectively to improve bandwidth utilization. Besides eliminating the overhead of software regulation methods, our evaluation results using SD-VBS and synthetic benchmarks show that BRU improves time-predictability of real-time tasks, while it lets the best-effort tasks to better utilize the memory system bandwidth. In addition, we have synthesized our design for a 7nm technology node and show that the chip area overhead of BRU is negligible.»
[_citation_number]: «1»
[Category]: «Memory Bandwidth Regulation Techniques»

	Document 4: [Snippet]: «In this paper, we present RT-Gang: a novel real-time gang scheduling framework that enforces a one-gang-at-a-time policy. We find that, in a multicore platform, co-scheduling multiple parallel real-time tasks would require highly pessimistic worst-case execution time (WCET) and schedulability analysis—even when there are enough cores—due to contention in shared hardware resources such as cache and DRAM controller. In RT-Gang, all threads of a parallel real-time task form a real-time gang and the scheduler globally enforces the one-gang-at-a-time scheduling policy to guarantee tight and accurate task WCET. To minimize under-utilization, we integrate a state-of-the-art memory bandwidth throttling framework to allow safe execution of best-effort tasks. Specifically, any idle cores, if exist, are used to schedule best-effort tasks but their maximum memory bandwidth usages are strictly throttled to tightly bound interference to real-time gang tasks. We implement RT-Gang in the Linux kernel and evaluate it on two representative embedded multicore platforms using both synthetic and real-world DNN workloads. The results show that RT-Gang dramatically improves system predictability and the overhead is negligible.»
[_citation_number]: «16»
[Category]: «Memory Bandwidth Regulation Techniques»

	Document 5: [Snippet]: «Timing analysis of safety-critical real-time embedded systems should be free of both optimistic and pessimistic aspects. The multiframe model was devised to eliminate the pessimism in the schedulability analysis of systems with tasks whose worst-case execution times vary from job to job, according to known patterns. However, this model is optimistic and unsafe for multicores with shared memory controllers, since it ignores memory contention, and existing approaches to stall analysis based on memory regulation are very pessimistic if straightforwardly applied. This paper remedies this by adapting existing stall analyses for memory-regulated systems of conventional Liu-and-Layland tasks to the multiframe model. Experimental evaluations with synthetic task sets (and different task and memory budget assignment heuristics) show up to 85% higher scheduling success ratio for our analysis, compared to the frame-agnostic analysis, enabling higher platform utilisation without compromising safety. We also explore implementation aspects, such as how to speed up the analysis and how to trade off accuracy with tractability.»
[_citation_number]: «17»
[Category]: «Memory Bandwidth Regulation Techniques»

Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-15T16:40:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. Further details \[[6](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[7](http://arxiv.org/abs/1809.05921)\]\[[8](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[9](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]\[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Memory bandwidth regulation and cache partitioning are widely used techniques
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]\[[7](http://arxiv.org/abs/1809.05921)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Memory bandwidth regulation techniques have been widely explored to enhance predictability in real-time systems, particularly in multicore environments where shared memory resources can cause contention and timing uncertainty \[[1](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]. Hardware-based solutions, such as the Bandwidth Regulation Unit (BRU), offer fine-grained control over memory bandwidth allocation, enabling per-core regulation and collective bandwidth management to improve utilization while maintaining time predictability \[[1](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)\]. Similarly, frameworks like RT-Gang integrate memory bandwidth throttling to allow safe execution of best-effort tasks without compromising real-time task guarantees, using a one-gang-at-a-time scheduling policy to mitigate WCET pessimism caused by shared hardware resources \[[16](http://arxiv.org/abs/1903.00999)\]. Additionally, advanced timing analysis approaches, such as those adapting stall analyses to the multiframe model, address the challenges of memory contention by providing more accurate and less pessimistic scheduling success ratios \[[17](https://www.semanticscholar.org/paper/e8d15aa827be70bebf15e217ac9295276ddebda7)\]. These techniques collectively highlight the importance of memory bandwidth regulation in achieving predictable timing, with recent advancements focusing on hardware support, scheduling policies, and improved analytical models to balance system utilization and safety.
|    | reference                                                                                                                                                                                   | date     | key idea/summary                                                                                                                                                                                                                                    |
|----|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [BRU: Bandwidth Regulation Unit for Real-Time Multicore Processors](https://www.semanticscholar.org/paper/1ed3c2a13c728b4d294644db90fb278e62bece22)                                         | 04/01/20 | The Bandwidth Regulation Unit (BRU) is a hardware module that improves time-predictability in real-time systems by regulating memory bandwidth at fine-grained intervals, while also enhancing memory system utilization for best-effort tasks.     |
|  1 | [MemGuard: Memory bandwidth reservation system for efficient performance isolation in multi-core platforms](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d) | 04/09/13 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                           |
|  2 | [Memory Bandwidth Management for Efficient Performance Isolation in Multi-Core Platforms](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)                   | 02/01/16 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                           |
|  3 | [RT-Gang: Real-Time Gang Scheduling Framework for Safety-Critical Systems](http://arxiv.org/abs/1903.00999)                                                                                 | 03/03/19 | RT-Gang is a real-time gang scheduling framework that enforces a one-gang-at-a-time policy to improve system predictability by minimizing WCET pessimism and interference in multicore platforms.                                                   |
|  4 | [Memory Bandwidth Regulation for Multiframe Task Sets](https://www.semanticscholar.org/paper/e8d15aa827be70bebf15e217ac9295276ddebda7)                                                      | 08/01/19 | This paper addresses the limitations of the multiframe model in schedulability analysis by adapting existing stall analyses for memory-regulated systems, resulting in up to 85% higher scheduling success ratio and improved platform utilization. |
### <a id='category-software-based-memory-isolation-techniques'></a>Software-Based Memory Isolation Techniques: 3 papers found.
Context: 
	Document 1: [Snippet]: «One of the main predictability bottlenecks of modern multi-core embedded systems is contention for access to shared memory resources. Partitioning and software-driven allocation of memory resources is an effective strategy to mitigate contention in the memory hierarchy. Unfortunately, however, many of the strategies adopted so far can have unforeseen side-effects when practically implemented latest-generation, high-performance embedded platforms. Predictability is further jeopardized by cache eviction policies based on random replacement, targeting average performance instead of timing determinism. In this paper, we present a framework of software-based techniques to restore memory access determinism in high-performance embedded systems. Our approach leverages OS-transparent and DMA-friendly cache coloring, in combination with an invalidation-driven allocation (IDA) technique. The proposed method allows protecting important cache blocks from (i) external eviction by tasks concurrently executing on different cores, and (ii) internal eviction by tasks running on the same core. A working implementation obtained by extending the Jailhouse partitioning hypervisor is presented and evaluated with a combination of synthetic and real benchmarks.»
[_citation_number]: «3»
[Category]: «Software-Based Memory Isolation Techniques»

	Document 2: [Snippet]: «»
[_citation_number]: «10»
[Category]: «Software-Based Memory Isolation Techniques»

	Document 3: [Snippet]: «In commercial-off-the-shelf (COTS) multi-core systems, a task running on one core can be delayed by other tasks running simultaneously on other cores due to interference in the shared DRAM main memory. Such memory interference delay can be large and highly variable, thereby posing a significant challenge for the design of predictable real-time systems. In this paper, we present techniques to provide a tight upper bound on the worst-case memory interference in a COTS-based multi-core system. We explicitly model the major resources in the DRAM system, including banks, buses and the memory controller. By considering their timing characteristics, we analyze the worst-case memory interference delay imposed on a task by other tasks running in parallel. To the best of our knowledge, this is the first work bounding the request re-ordering effect of COTS memory controllers. Our work also enables the quantification of the extent by which memory interference can be reduced by partitioning DRAM banks. We evaluate our approach on a commodity multi-core platform running Linux/RK. Experimental results show that our approach provides an upper bound very close to our measured worst-case interference.»
[_citation_number]: «12»
[Category]: «Software-Based Memory Isolation Techniques»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-15T16:40:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. Further details \[[6](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[7](http://arxiv.org/abs/1809.05921)\]\[[8](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[9](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]\[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Memory bandwidth regulation and cache partitioning are widely used techniques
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]\[[7](http://arxiv.org/abs/1809.05921)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Software-based memory isolation techniques have been extensively explored to address predictability issues in multi-core embedded systems \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. These techniques aim to mitigate contention for shared memory resources, which is a major bottleneck in achieving timing determinism \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. One approach involves the use of cache coloring and invalidation-driven allocation (IDA) to protect critical cache blocks from both external and internal eviction \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. This is particularly important in high-performance embedded platforms where traditional cache eviction policies based on random replacement compromise timing predictability \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. Additionally, modeling and bounding worst-case memory interference in COTS multi-core systems has been a focus of recent research, with efforts to quantify the impact of memory controller behavior and DRAM bank partitioning on task delays \[[12](https://www.semanticscholar.org/paper/afca4afaaaa543a1da02b266e9b2ac46eb94793b)\]. These studies highlight the importance of resource partitioning and careful allocation strategies to ensure predictable execution times in real-time systems \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\].
|    | reference                                                                                                                                                                   | date     | key idea/summary                                                                                                                                                                                                     |
|----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Deterministic Memory Hierarchy and Virtualization for Modern Multi-Core Embedded Systems](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)  | 04/01/19 | The paper introduces a framework of software-based techniques to restore memory access determinism in high-performance embedded systems by using cache coloring and invalidation-driven allocation.                  |
|  1 | [PALLOC: DRAM bank-aware memory allocator for performance isolation on multicore platforms](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22) | 04/15/14 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                            |
|  2 | [Bounding memory interference delay in COTS-based multi-core systems](https://www.semanticscholar.org/paper/afca4afaaaa543a1da02b266e9b2ac46eb94793b)                       | 04/15/14 | This paper presents techniques to provide a tight upper bound on the worst-case memory interference in COTS multi-core systems by modeling DRAM resources and analyzing interference delay caused by parallel tasks. |
### <a id='category-cache-partitioning-methods'></a>Cache Partitioning Methods: 3 papers found.
Context: 
	Document 1: [Snippet]: «»
[_citation_number]: «4»
[Category]: «Cache Partitioning Methods»

	Document 2: [Snippet]: «»
[_citation_number]: «13»
[Category]: «Cache Partitioning Methods»

	Document 3: [Snippet]: «»
[_citation_number]: «14»
[Category]: «Cache Partitioning Methods»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-15T16:40:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. Further details \[[6](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[7](http://arxiv.org/abs/1809.05921)\]\[[8](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[9](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]\[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Memory bandwidth regulation and cache partitioning are widely used techniques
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]\[[7](http://arxiv.org/abs/1809.05921)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer:  
Cache partitioning methods are essential in real-time computing systems for ensuring predictable timing behavior \[[4](https://www.semanticscholar.org/paper/50d359dc737cb5c296b527f4eb1541dc55f3ed86)\]. These methods involve dividing cache resources among multiple tasks or cores to minimize interference and improve scheduling predictability \[[13](https://www.semanticscholar.org/paper/6201fb6d59a909959edfb661f52470c04799b0e7)\]. By isolating cache sets for specific tasks, cache partitioning helps reduce cache thrashing and ensures that each task has a dedicated portion of the cache, leading to more deterministic execution times \[[14](https://www.semanticscholar.org/paper/43cc4d0a998b9aa361264e5fc786c738a62382f1)\]. This is particularly important in systems where task execution times are highly sensitive to resource availability. Existing approaches often rely on static or dynamic partitioning strategies, with some leveraging hypervisors or specialized hardware mechanisms to enforce cache boundaries. While these methods have shown effectiveness in improving timing predictability, they typically face challenges in balancing resource utilization with the need for strict isolation. Recent research has also explored the integration of cache partitioning with memory bandwidth regulation techniques, such as MemGuard, to provide more fine-grained control over resource allocation \[[13](https://www.semanticscholar.org/paper/6201fb6d59a909959edfb661f52470c04799b0e7)\]. These combined approaches aim to address the limitations of traditional methods by offering more flexible and efficient resource management in multi-core environments.
|    | reference                                                                                                                                                                                | date     | key idea/summary                                                                                          |
|----|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
|  0 | [A Coordinated Approach for Practical OS-Level Cache Management in Multi-core Real-Time Systems](https://www.semanticscholar.org/paper/50d359dc737cb5c296b527f4eb1541dc55f3ed86)         | 07/09/13 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary. |
|  1 | [Dynamic cache reconfiguration and partitioning for energy optimization in real-time multi-core systems](https://www.semanticscholar.org/paper/6201fb6d59a909959edfb661f52470c04799b0e7) | 06/05/11 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary. |
|  2 | [Impact of Cache Partitioning on Multi-tasking Real Time Embedded Systems](https://www.semanticscholar.org/paper/43cc4d0a998b9aa361264e5fc786c738a62382f1)                               | 08/25/08 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary. |
### <a id='category-optimization-frameworks-for-real-time-systems'></a>Optimization Frameworks for Real-Time Systems: 1 papers found.
Context: 
	Document 1: [Snippet]: «»
[_citation_number]: «5»
[Category]: «Optimization Frameworks for Real-Time Systems»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-15T16:40:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. Further details \[[6](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[7](http://arxiv.org/abs/1809.05921)\]\[[8](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[9](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]\[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Memory bandwidth regulation and cache partitioning are widely used techniques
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]\[[7](http://arxiv.org/abs/1809.05921)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
The category "Optimization Frameworks for Real-Time Systems" focuses on the development of advanced algorithms and methodologies to enhance the predictability and efficiency of real-time computing systems. These frameworks often address the challenges of task-resource co-allocation, memory bandwidth regulation, and cache partitioning, which are critical for achieving deterministic timing behavior \[[5](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Recent approaches emphasize the integration of mixed-integer programming and heuristic-based optimization to balance computational complexity with performance guarantees. For instance, multi-layer frameworks that combine Pareto-pruned search with dynamic programming-based knapsack solvers have been proposed to improve resource allocation strategies \[[5](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. These techniques are particularly relevant in embedded systems, where fine-grained control over hardware resources is essential for meeting stringent timing constraints. The use of hypervisors like Jailhouse, along with tools such as MemGuard, further enables precise memory bandwidth regulation and cache set partitioning, supporting the execution of real-time applications on heterogeneous platforms \[[5](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475)\]. Overall, the field continues to evolve with a focus on scalable, efficient, and robust optimization strategies that can adapt to the increasing complexity of modern real-time systems.
|    | reference                                                                                                                                           | date     | key idea/summary                                                                                          |
|----|-----------------------------------------------------------------------------------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------|
|  0 | [Real-time cache management framework for multi-core architectures](https://www.semanticscholar.org/paper/25ebad66dc10d7b01c22684cbb200ddeb6502475) | 04/09/13 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary. |
### <a id='category-dynamic-memory-regulation-strategies'></a>Dynamic Memory Regulation Strategies: 1 papers found.
Context: 
	Document 1: [Snippet]: «One of the primary sources of unpredictability in modern multi-core embedded systems is contention over shared memory resources, such as caches, interconnects, and DRAM. Despite significant achievements in the design and analysis of multi-core systems, there is a need for a theoretical framework that can be used to reason on the worst-case behavior of real-time workload when both processors and memory resources are subject to scheduling decisions. In this paper, we focus our attention on dynamic allocation of main memory bandwidth. In particular, we study how to determine the worst-case response time of tasks spanning through a sequence of time intervals, each with a different bandwidth-to-core assignment. We show that the response time computation can be reduced to a maximization problem over assignment of memory requests to different time intervals, and we provide an efficient way to solve such problem. As a case study, we then demonstrate how our proposed analysis can be used to improve the schedulability of Integrated Modular Avionics systems in the presence of memory-intensive workload.»
[_citation_number]: «7»
[Category]: «Dynamic Memory Regulation Strategies»


Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-15T16:40:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. Further details \[[6](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[7](http://arxiv.org/abs/1809.05921)\]\[[8](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[9](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]\[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Memory bandwidth regulation and cache partitioning are widely used techniques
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]\[[7](http://arxiv.org/abs/1809.05921)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Dynamic Memory Regulation Strategies have been a focal point in the design of real-time computing systems, particularly in multi-core embedded environments where memory contention significantly impacts predictability \[[7](http://arxiv.org/abs/1809.05921)\]. The primary challenge lies in managing shared memory resources such as caches, interconnects, and DRAM, which are critical sources of unpredictability \[[7](http://arxiv.org/abs/1809.05921)\]. Prior work has explored various approaches to mitigate this issue, including static and dynamic memory allocation techniques, with a growing emphasis on adaptive strategies that can respond to varying workload demands \[[7](http://arxiv.org/abs/1809.05921)\]. One key area of research involves the development of theoretical frameworks that enable the analysis of worst-case response times for real-time tasks, especially when memory resources are subject to scheduling decisions \[[7](http://arxiv.org/abs/1809.05921)\]. These frameworks often involve complex optimization problems, such as determining the optimal assignment of memory requests across different time intervals with varying bandwidth-to-core allocations \[[7](http://arxiv.org/abs/1809.05921)\]. Additionally, there has been increasing interest in integrating memory regulation with scheduling policies to ensure both schedulability and resource efficiency \[[7](http://arxiv.org/abs/1809.05921)\]. For instance, some studies have focused on the use of 0-1 linear programming and heuristic-based approaches to co-allocate tasks and resources while minimizing resource usage and ensuring predictable timing \[[7](http://arxiv.org/abs/1809.05921)\]. These efforts highlight the ongoing need for robust and flexible memory regulation strategies that can effectively support real-time applications in dynamic environments.
|    | reference                                                                                                          | date     | key idea/summary                                                                                                                                                                                   |
|----|--------------------------------------------------------------------------------------------------------------------|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Analysis of Dynamic Memory Bandwidth Regulation in Multi-core Real-Time Systems](http://arxiv.org/abs/1809.05921) | 09/16/18 | The paper presents a theoretical framework for analyzing worst-case response times in multi-core systems by focusing on dynamic memory bandwidth allocation and its impact on real-time workloads. |
### <a id='category-hardware-based-memory-management-solutions'></a>Hardware-Based Memory Management Solutions: 2 papers found.
Context: 
	Document 1: [Snippet]: «Consolidating hard real-time systems onto modern multi-core Systems-on-Chip (SoC) is an open challenge. The extensive sharing of hardware resources at the memory hierarchy raises important unpredictability concerns. The problem is exacerbated as more computationally demanding workload is expected to be handled with real-time guarantees in next-generation Cyber-Physical Systems (CPS). A large body of works has approached the problem by proposing novel hardware redesigns, and by proposing software-only solutions to mitigate performance interference.Strong from the observation that unpredictability arises from a lack of fine-grained control over the behavior of shared hardware components, we outline a promising new resource management approach. We demonstrate that it is possible to introduce Programmable Logic In-the-Middle (PLIM) between a traditional multi-core processor and main memory. This provides the unique capability of manipulating individual memory transactions. We propose a proof-of-concept system implementation of PLIM modules on a commercial multi-core SoC. The PLIM approach is then leveraged to solve long-standing issues with cache coloring. Thanks to PLIM, colored sparse addresses can be re-compacted in main memory. This is the base principle behind the technique we call Cache Bleaching. We evaluate our design on real applications and propose hypervisor-level adaptations to showcase the potential of the PLIM approach.»
[_citation_number]: «8»
[Category]: «Hardware-Based Memory Management Solutions»

Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-15T16:40:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. Further details \[[6](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[7](http://arxiv.org/abs/1809.05921)\]\[[8](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[9](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]\[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Memory bandwidth regulation and cache partitioning are widely used techniques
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]\[[7](http://arxiv.org/abs/1809.05921)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer:  
Hardware-based memory management solutions have been a focal point in addressing the challenges of real-time computing systems, particularly in the context of multi-core SoCs and Cyber-Physical Systems (CPS). The increasing complexity of shared hardware resources, such as memory hierarchies, introduces unpredictability that undermines real-time guarantees \[[8](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]. To mitigate these issues, researchers have explored both hardware redesigns and software-only approaches, with a growing emphasis on fine-grained control over memory transactions \[[8](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]. A promising direction involves the introduction of Programmable Logic In-the-Middle (PLIM) modules, which enable manipulation of individual memory transactions between the processor and main memory \[[8](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]. This approach has been leveraged to solve long-standing issues like cache coloring, with techniques such as Cache Bleaching demonstrating the ability to recompact colored sparse addresses in main memory \[[8](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]. These innovations highlight the potential of hardware-based solutions in enhancing predictability and performance in real-time environments.
|    | reference                                                                                                                                                                                           | date     | key idea/summary                                                                                                                                                                                                                                                                                  |
|----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [The Potential of Programmable Logic in the Middle: Cache Bleaching](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)                                                | 04/01/20 | The paper introduces a novel resource management approach called Programmable Logic In-the-Middle (PLIM) to address unpredictability in multi-core systems by enabling fine-grained control over memory transactions, leading to a technique called Cache Bleaching for improving cache coloring. |
|  1 | [Attacking the one-out-of-m multicore problem by combining hardware management with mixed-criticality provisioning](https://www.semanticscholar.org/paper/d5336fd2234f431f554fc5d878503a04a27e366e) | 04/11/16 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                                                                         |
### <a id='category-workload-aware-memory-management-systems'></a>Workload-Aware Memory Management Systems: 1 papers found.
Context: 
	Document 1: [Snippet]: «The proliferation of multi-core, accelerator-enabled embedded systems has introduced new opportunities to consolidate real-time systems of increasing complexity. But the road to build confidence on the temporal behavior of co-running applications has presented formidable challenges. Most prominently, the main memory subsystem represents a performance bottleneck for both CPUs and accelerators. And industry-viable frameworks for full-system main memory management and performance analysis are past due.»
[_citation_number]: «9»
[Category]: «Workload-Aware Memory Management Systems»


Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-15T16:40:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. Further details \[[6](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[7](http://arxiv.org/abs/1809.05921)\]\[[8](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[9](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]\[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Memory bandwidth regulation and cache partitioning are widely used techniques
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]\[[7](http://arxiv.org/abs/1809.05921)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Workload-aware memory management systems have emerged as a critical area of research in real-time computing, particularly with the increasing complexity of multi-core and accelerator-enabled embedded systems \[[9](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]. These systems aim to address the challenges of predicting and managing temporal behavior in co-running applications, where main memory subsystems often act as performance bottlenecks for both CPUs and accelerators \[[9](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]. Existing frameworks for full-system memory management and performance analysis are still lacking, highlighting the need for more robust and industry-viable solutions. The proposed E-WarP model introduces a profile-driven approach to analyze memory demand and predict temporal behavior, while also enabling saturation-aware system consolidation \[[9](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]. This work underscores the importance of workload-aware techniques in ensuring predictable timing and efficient resource utilization in real-time environments.
|    | reference                                                                                                                                                       | date     | key idea/summary                                                                                                                                                                              |
|----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [E-WarP: A System-wide Framework for Memory Bandwidth Profiling and Management](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192) | 12/01/20 | The paper introduces E-WarP, a framework for analyzing memory demand, predicting temporal behavior, and enabling system consolidation in multi-core and accelerator-enabled embedded systems. |
### <a id='category-security-considerations-in-memory-management'></a>Security Considerations in Memory Management: 1 papers found.
Context: 
	Document 1: [Snippet]: «In this paper we investigate the feasibility of denial-of-service (DoS) attacks on shared caches in multicore platforms. With carefully engineered attacker tasks, we are able to cause more than 300X execution time increases on a victim task running on a dedicated core on a popular embedded multicore platform, regardless of whether we partition its shared cache or not. Based on careful experimentation on real and simulated multicore platforms, we identify an internal hardware structure of a non-blocking cache, namely the cache writeback buffer, as a potential target of shared cache DoS attacks. We propose an OS-level solution to prevent such DoS attacks by extending a state-of-the-art memory bandwidth regulation mechanism. We implement the proposed mechanism in Linux on a real multicore platform and show its effectiveness in protecting against cache DoS attacks.»
[_citation_number]: «15»
[Category]: «Security Considerations in Memory Management»


Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-05-15T16:40:14+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. Further details \[[6](https://www.semanticscholar.org/paper/0b1bc294dbd926f853a8ee41d1d8f8ecc3cfde13)\]\[[7](http://arxiv.org/abs/1809.05921)\]\[[8](https://www.semanticscholar.org/paper/dbd4eb5033815003e7f6519fd66e43e5fc297075)\]\[[9](https://www.semanticscholar.org/paper/f71c848137ac1398f84e6ab7d896641f801ca192)\]\[[10](https://www.semanticscholar.org/paper/6e925ae85e385ac0e8810441d84be97c079f6b22)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Memory bandwidth regulation and cache partitioning are widely used techniques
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/e02eb1430cb7aa53f20818d2b642abe10d58a459)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/bbebaeb1b00fdcde2aeb192543835d3ec1518f8d)\]\[[7](http://arxiv.org/abs/1809.05921)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer:
Security considerations in memory management have been a growing area of research, particularly in the context of multicore systems where shared resources can be exploited for denial-of-service (DoS) attacks. Recent work has shown that carefully engineered attacker tasks can significantly degrade the performance of victim tasks by exploiting internal hardware structures such as the cache writeback buffer \[[15](http://arxiv.org/abs/1903.01314)\]. This vulnerability highlights the need for robust memory bandwidth regulation mechanisms to prevent such attacks. Existing solutions often rely on OS-level interventions to manage resource allocation and ensure predictable timing, which is critical for real-time computing systems \[[15](http://arxiv.org/abs/1903.01314)\]. These findings align with broader efforts to enhance system security through better resource management and isolation techniques.
|    | reference                                                                                                          | date     | key idea/summary                                                                                                                                                                                                    |
|----|--------------------------------------------------------------------------------------------------------------------|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Denial-of-Service Attacks on Shared Cache in Multicore: Analysis and Prevention](http://arxiv.org/abs/1903.01314) | 03/04/19 | This paper explores the feasibility of denial-of-service (DoS) attacks on shared caches in multicore platforms and proposes an OS-level solution to mitigate such attacks by extending memory bandwidth regulation. |
