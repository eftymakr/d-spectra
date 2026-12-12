## Related Works

Memory bandwidth regulation and cache partitioning have been extensively studied for achieving predictable timing in real-time computing systems \[[1](http://arxiv.org/abs/2310.02959)\]. These techniques are often combined with partitioned scheduling to manage task execution times, which are highly dependent on allocated resources \[[2](http://arxiv.org/abs/1809.05921)\]. Prior work has focused on optimizing resource allocation and task scheduling to improve schedulability and reduce resource usage \[[3](http://arxiv.org/abs/2410.14003)\].

Several approaches have been proposed to co-optimize cache partitioning and task scheduling. For example, \[[4](http://arxiv.org/abs/2302.11236)\] introduces a hybrid multi-layer design space exploration technique that interleaves cache partitioning, task allocation, and schedulability analysis. This approach uses a breadth-first search with proactive pruning for cache partitioning, a first-fit heuristic for task allocation, and a recurrence relation for schedulability analysis. The results show that this method improves real-time schedulability by up to 233.6% for highly cache-sensitive tasks \[[4](http://arxiv.org/abs/2302.11236)\]. Similarly, \[[5](http://arxiv.org/abs/2502.02437)\] explores dynamic memory bandwidth regulation, focusing on how to determine worst-case response times for tasks spanning different time intervals with varying bandwidth-to-core assignments. The work highlights the importance of considering memory bandwidth in real-time scheduling \[[5](http://arxiv.org/abs/2502.02437)\].

Cache partitioning has also been studied in the context of improving performance and reducing contention. \[[6](http://arxiv.org/abs/2501.08484)\] proposes a per-bank bandwidth regulation approach for multi-banked shared LLCs, aiming to prevent unnecessary throttling of non-contended banks. This method improves performance by up to 3.66× compared to prior bank-oblivious approaches \[[6](http://arxiv.org/abs/2501.08484)\]. Additionally, \[[7](http://arxiv.org/abs/2102.11528)\] presents a coordinated management mechanism for cache partitioning, bandwidth partitioning, and prefetch throttling, which dynamically manages these resources to reduce average memory access time and improve performance. The results show that this coordinated approach outperforms state-of-the-art techniques by up to 50% \[[7](http://arxiv.org/abs/2102.11528)\].

In the area of cache-aware scheduling, \[[8](http://arxiv.org/abs/1312.4509)\] proposes a static scheduling method for hard real-time multicore systems based on communication affinities. This approach minimizes L1 data cache misses by leveraging communication patterns between tasks \[[8](http://arxiv.org/abs/1312.4509)\]. Furthermore, \[[9](http://arxiv.org/abs/1809.02892)\] introduces a dependency-graph approach for multiprocessor real-time synchronization, which helps manage resource sharing and task prioritization. This method is particularly useful for frame-based real-time tasks with periodic execution \[[9](http://arxiv.org/abs/1809.02892)\].

For energy-efficient scheduling, \[[10](http://arxiv.org/abs/1607.07763)\] presents three novel mathematical optimization formulations for heterogeneous multiprocessor scheduling. These formulations aim to reduce energy consumption while maintaining schedulability, showing up to 40% energy savings for certain tasksets \[[10](http://arxiv.org/abs/1607.07763)\]. Additionally, \[[11](http://arxiv.org/abs/2201.11638)\] introduces a reuse-aware cache partitioning framework that improves cache hit rates and performance by preventing shared data from being evicted or replicated across partitions \[[11](http://arxiv.org/abs/2201.11638)\].

Finally, \[[12](http://arxiv.org/abs/1903.00999)\] presents RT-Gang, a real-time gang scheduling framework that enforces a one-gang-at-a-time policy to guarantee accurate WCET and schedulability. This approach integrates memory bandwidth throttling to allow safe execution of best-effort tasks while maintaining predictability \[[12](http://arxiv.org/abs/1903.00999)\].

### References

1. \[[1](http://arxiv.org/abs/2310.02959)\] http://arxiv.org/abs/2310.02959  
2. \[[2](http://arxiv.org/abs/1809.05921)\] http://arxiv.org/abs/2310.02959  
3. \[[3](http://arxiv.org/abs/2410.14003)\] http://arxiv.org/abs/2310.02959  
4. \[[4](http://arxiv.org/abs/2302.11236)\] http://arxiv.org/abs/2310.02959  
5. \[[5](http://arxiv.org/abs/2502.02437)\] http://arxiv.org/abs/1809.05921  
6. \[[6](http://arxiv.org/abs/2501.08484)\] http://arxiv.org/abs/2410.14003  
7. \[[7](http://arxiv.org/abs/2102.11528)\] http://arxiv.org/abs/2102.11528  
8. \[[8](http://arxiv.org/abs/1312.4509)\] http://arxiv.org/abs/1312.4509  
9. \[[9](http://arxiv.org/abs/1809.02892)\] http://arxiv.org/abs/1809.02892  
10. \[[10](http://arxiv.org/abs/1607.07763)\] http://arxiv.org/abs/1607.07763  
11. \[[11](http://arxiv.org/abs/2201.11638)\] http://arxiv.org/abs/2201.11638  
12. \[[12](http://arxiv.org/abs/1903.00999)\] http://arxiv.org/abs/1903.00999
