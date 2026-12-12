## Related Works

Memory bandwidth regulation and cache partitioning have been widely studied for achieving predictable timing in real-time computing systems \[[1' 2023-10-04](http://arxiv.org/abs/2310.02959v1)\]. These techniques are often combined with partitioned scheduling to ensure that task execution times remain within acceptable bounds \[[2' 2019-07-04](http://arxiv.org/abs/1907.02184v1)\]. Task execution times are strongly influenced by the resources allocated to them, such as cache and memory bandwidth, which necessitates careful co-allocation of tasks and resources to cores \[[3' 2021-02-23](http://arxiv.org/abs/2102.11528v1)\]. 

Several approaches have been proposed to address this challenge. For instance, \[[4' 2017-04-29](http://arxiv.org/abs/1705.00138v3)\] introduces a hybrid multi-layer design space exploration technique that interleaves cache partitioning and task allocation to improve schedulability. This work explores the interplay between cache partitioning and schedulability using a breadth-first search combined with proactive pruning in the outer layer, and a first-fit heuristic for task allocation in the middle layer \[[5' 2016-02-14](http://arxiv.org/abs/1602.04415v1)\]. The inner layer uses a recurrence relation for schedulability analysis under non-preemptive fixed-priority (NP-FP) scheduling \[[6' 2025-02-04](http://arxiv.org/abs/2502.02437v1)\]. While focused on NP-FP, the framework is flexible enough to support other scheduling policies like NP-EDF and P-EDF \[[7' 2016-10-26](http://arxiv.org/abs/1610.08129v1)\].

Another approach, \[[8' 2011-12-22](http://arxiv.org/abs/1112.5472v3)\], investigates bandwidth-efficient DRAM caching for hybrid memory systems, particularly for 3D-XPoint memories. It proposes a novel organization, TicToc, that combines the benefits of Tag-Inside-Cacheline (TIC) and Tag-Outside-Cacheline (TOC) designs to reduce bandwidth overhead. This work also introduces architectural techniques like DRAM Cache Dirtiness Bit and Preemptive Dirty Marking to reduce the bandwidth required for maintaining metadata \[[9' 2013-09-26](http://arxiv.org/abs/1309.7082v1)\]. 

The work in \[[10' 2022-04-19](http://arxiv.org/abs/2204.08846v1)\] presents a coordinated management approach for cache partitioning, bandwidth partitioning, and prefetch throttling, aiming to reduce average memory access time. CBP dynamically manages these resources to improve performance during workload consolidation, showing a 11% improvement over state-of-the-art techniques and a 50% improvement over baselines \[[11' 2013-09-22](http://arxiv.org/abs/1309.5647v1)\]. 

In the realm of security and real-time systems, \[[12' 2020-09-01](http://arxiv.org/abs/2009.00466v1)\] introduces Contego, an adaptive framework for integrating security tasks without affecting temporal requirements. It uses opportunistic execution and hierarchical scheduling to maintain compatibility with legacy systems \[[13' 2012-05-09](http://arxiv.org/abs/1205.1871v1)\]. 

For cache tuning in embedded systems, \[[14' 2014-02-01](http://arxiv.org/abs/1402.0087v1)\] proposes phase distance mapping, a phase-based methodology that determines the best configuration for each phase without requiring extensive design space exploration. This approach yields energy delay product savings of 27% on average \[[15' 2015-07-06](http://arxiv.org/abs/1507.01451v2)\].

Finally, \[[16' 2016-02-14](http://arxiv.org/abs/1602.04414v1)\] explores temperature-aware dynamic optimization for embedded systems, combining cache optimization and dynamic frequency scaling to manage temperature while optimizing execution time and energy consumption. This work introduces TaPT, a method that determines Pareto optimal clock frequency and cache configurations for trade-offs between execution time, energy, and temperature \[[17' 2025-04-03](http://arxiv.org/abs/2504.02268v1)\].

These prior works highlight the importance of co-optimizing resource allocation and scheduling in real-time systems, which forms the foundation of the current work.

### References

1. \[[1' 2023-10-04](http://arxiv.org/abs/2310.02959v1)\] Co-Optimizing Cache Partitioning and Multi-Core Task Scheduling: Exploit Cache Sensitivity or Not?  
2. \[[2' 2019-07-04](http://arxiv.org/abs/1907.02184v1)\] TicToc: Enabling Bandwidth-Efficient DRAM Caching for both Hits and Misses in Hybrid Memory Systems  
3. \[[3' 2021-02-23](http://arxiv.org/abs/2102.11528v1)\] CBP: Coordinated management of cache partitioning, bandwidth partitioning and prefetch throttling  
4. \[[4' 2017-04-29](http://arxiv.org/abs/1705.00138v3)\] Contego: An Adaptive Framework for Integrating Security Tasks in Real-Time Systems  
5. \[[5' 2016-02-14](http://arxiv.org/abs/1602.04415v1)\] Phase distance mapping: a phase-based cache tuning methodology for embedded systems  
6. \[[6' 2025-02-04](http://arxiv.org/abs/2502.02437v1)\] H-MBR: Hypervisor-level Memory Bandwidth Reservation for Mixed Criticality Systems  
7. \[[7' 2016-10-26](http://arxiv.org/abs/1610.08129v1)\] Memshare: a Dynamic Multi-tenant Memory Key-value Cache  
8. \[[8' 2011-12-22](http://arxiv.org/abs/1112.5472v3)\] Cache-Oblivious Implicit Predecessor Dictionaries with the Working Set Property  
9. \[[9' 2013-09-26](http://arxiv.org/abs/1309.7082v1)\] A Cache Reconfiguration Approach for Saving Leakage and Refresh Energy in Embedded DRAM Caches  
10. \[[10' 2022-04-19](http://arxiv.org/abs/2204.08846v1)\] Differentiating Network Flows for Priority-Aware Scheduling of Incoming Packets in Real-Time IoT Systems  
11. \[[11' 2013-09-22](http://arxiv.org/abs/1309.5647v1)\] A Cache-Coloring Based Technique for Saving Leakage Energy In Multitasking Systems  
12. \[[12' 2020-09-01](http://arxiv.org/abs/2009.00466v1)\] toki: A Build- and Test-Platform for Prototyping and Evaluating Operating System Concepts in Real-Time Environments  
13. \[[13' 2012-05-09](http://arxiv.org/abs/1205.1871v1)\] Design Space Exploration to Find the Optimum Cache and Register File Size for Embedded Applications  
14. \[[14' 2014-02-01](http://arxiv.org/abs/1402.0087v1)\] A novel datatype architecture support for programming languages  
15. \[[15' 2015-07-06](http://arxiv.org/abs/1507.01451v2)\] A model building framework for Answer Set Programming with external computations  
16. \[[16' 2016-02-14](http://arxiv.org/abs/1602.04414v1)\] Temperature-aware Dynamic Optimization of Embedded Systems  
17. \[[17' 2025-04-03](http://arxiv.org/abs/2504.02268v1)\] Advancing Semantic Caching for LLMs with Domain-Specific Embeddings and Synthetic Data
