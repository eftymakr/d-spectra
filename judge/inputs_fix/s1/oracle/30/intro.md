## Related Works

Modern databases often adopt weak isolation levels to achieve high throughput and partition tolerance, sacrificing strong transactional guarantees for performance \[[1]()\]. This trade-off has led to the emergence of isolation bugs in production systems, where databases fail to uphold their data-consistency contracts \[[1]()\]. Black-box testing has become a critical technique for detecting such bugs by verifying whether transaction histories adhere to prescribed isolation levels \[[1]()\]. However, the efficiency of these testers remains a challenge, particularly for large-scale workloads \[[1]()\].

Several studies have investigated the computational complexity of isolation testing. For instance, it has been shown that testing strong isolation levels, such as serializability, is NP-complete \[[2](http://arxiv.org/abs/1908.04509)\]. In contrast, weak isolation levels like Read Committed (RC), Read Atomic (RA), and Causal Consistency (CC) have been found to be testable in polynomial time, which has enabled the scalability of testing tools \[[1]()\]. However, existing testers often exhibit large polynomial complexity, limiting their applicability to moderate-sized workloads \[[1]()\].

Efforts to improve the efficiency of isolation testing have led to the development of specialized tools. For example, PolySI is a black-box checker designed to efficiently verify Snapshot Isolation (SI) in databases, using generalized polygraphs and SMT solvers to detect anomalies \[[3](http://arxiv.org/abs/2301.07313)\]. Similarly, Viper is a fast SI checker that leverages advanced constraint-solving techniques to enhance performance \[[13]()\]. These tools have demonstrated effectiveness in identifying SI violations in production cloud databases \[[3](http://arxiv.org/abs/2301.07313)\].

The complexity of testing weak isolation levels has also been analyzed in the context of memory models and concurrency. For example, the problem of checking transactional consistency under various models, such as read committed, read atomic, and causal consistency, has been shown to be polynomial time checkable \[[2](http://arxiv.org/abs/1908.04509)\]. However, models like prefix consistency and snapshot isolation are NP-complete \[[2](http://arxiv.org/abs/1908.04509)\]. This highlights the computational challenges associated with verifying weak isolation guarantees \[[2](http://arxiv.org/abs/1908.04509)\].

In addition, the problem of verifying causal consistency has been shown to be NP-complete for single executions, and undecidable for all executions \[[4](http://arxiv.org/abs/1611.00580)\]. These results underscore the inherent difficulty of ensuring correctness in distributed systems \[[4](http://arxiv.org/abs/1611.00580)\]. Furthermore, the hardness of weak-memory testing has been demonstrated across various models, including C11-style memory models and Release-Acquire variants \[[5](http://arxiv.org/abs/2311.04302)\]. These findings suggest that the complexity of consistency checking remains a significant challenge in concurrent programming \[[5](http://arxiv.org/abs/2311.04302)\].

Recent work has focused on developing efficient algorithms for consistency checking. For example, optimal reads-from consistency checking for C11-style memory models has been studied, with results showing that certain variants can be solved in nearly-linear time \[[6](http://arxiv.org/abs/2304.03714)\]. These advancements have led to the implementation of new algorithms in tools like TruSt and C11Tester, improving the performance of consistency checking \[[6](http://arxiv.org/abs/2304.03714)\].

In summary, the related work highlights the trade-offs between consistency and performance in modern databases, the challenges of verifying weak isolation guarantees, and the ongoing efforts to develop efficient testing tools. These studies provide a foundation for the development of AWDIT, a highly-efficient and provably optimal tester for weak database isolation \[[1]()\].

### References

1. \[[1]()\] On the Complexity of Checking Transactional Consistency  
2. \[[2](http://arxiv.org/abs/1908.04509)\] On the Complexity of Checking Transactional Consistency  
3. \[[3](http://arxiv.org/abs/2301.07313)\] Efficient Black-box Checking of Snapshot Isolation in Databases  
4. \[[4](http://arxiv.org/abs/1611.00580)\] On Verifying Causal Consistency  
5. \[[5](http://arxiv.org/abs/2311.04302)\] How Hard is Weak-Memory Testing?  
6. \[[6](http://arxiv.org/abs/2304.03714)\] Optimal Reads-From Consistency Checking for C11-Style Memory Models
