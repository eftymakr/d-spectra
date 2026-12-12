## Related Works

Modern databases often trade strong transaction isolation for weak isolation guarantees to achieve low latency and high throughput, particularly in distributed systems \[[1](http://arxiv.org/abs/2504.02344)\]. This trade-off has led to the emergence of isolation bugs that violate data-consistency contracts in production databases \[[1](http://arxiv.org/abs/2504.02344)\]. Black-box testing has become a prominent technique for detecting such bugs by verifying whether transaction histories adhere to prescribed isolation levels \[[1](http://arxiv.org/abs/2504.02344)\].

Several studies have explored the complexity of isolation testing. It has been established that checking strong isolation levels, such as serializability and snapshot isolation, is NP-complete \[[8](http://arxiv.org/abs/1908.04509)\]. However, weak isolation levels like read committed (RC), read atomic (RA), and causal consistency (CC) have been shown to be testable in polynomial time \[[8](http://arxiv.org/abs/1908.04509)\]. This has enabled the development of scalable testing tools, although existing testers often suffer from high polynomial complexity, limiting their applicability to moderate-sized workloads \[[1](http://arxiv.org/abs/2504.02344)\].

To address these limitations, researchers have proposed various approaches. For instance, MTC introduces Mini-Transactions (MTs) to reduce the overhead of history generation and verification, achieving linear or quadratic time complexity for strong isolation levels \[[1](http://arxiv.org/abs/2504.02344)\]. Similarly, Plume presents an efficient and complete black-box checker for weak isolation levels, leveraging vectors and tree clocks to accelerate isolation checking \[[2](https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add)\]. It has been demonstrated that Plume can reproduce known violations and detect new bugs in production databases \[[2](https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add)\].

The formalization of weak isolation levels in separation logic has also been explored. A paper formalizes three weak isolation levels—read uncommitted, read committed, and snapshot isolation—using separation logic, demonstrating that these specifications can be verified against executable implementations \[[3](http://arxiv.org/abs/2501.14421)\]. This work provides a foundation for formally verifying weak isolation guarantees \[[3](http://arxiv.org/abs/2501.14421)\].

MonkeyDB is another tool designed to test correctness under weak isolation levels. It uses a logical specification of the isolation level to compute possible return values for read operations and returns a value randomly from this set, providing good coverage of weak behaviors \[[4](http://arxiv.org/abs/2103.02830)\]. This approach helps developers test the robustness of their applications against weak isolation \[[4](http://arxiv.org/abs/2103.02830)\].

Viper is a fast snapshot isolation checker that is sound, complete, and efficient. It introduces BC-polygraphs to represent transaction dependencies and uses heuristic pruning to accelerate checking \[[6](https://www.semanticscholar.org/paper/9f96a48d2bc0e77004b32960495685be6c301c63)\]. Viper supports various SI variants and improves over baselines by 15× in workload sizes \[[6](https://www.semanticscholar.org/paper/9f96a48d2bc0e77004b32960495685be6c301c63)\].

The complexity of checking transactional consistency has also been studied. It has been shown that consistency models like RC, RA, and causal consistency are polynomial-time checkable, while snapshot isolation and prefix consistency are NP-complete \[[8](http://arxiv.org/abs/1908.04509)\]. These results complement previous findings on the NP-completeness of serializability \[[8](http://arxiv.org/abs/1908.04509)\].

In summary, while existing tools have made progress in testing weak isolation levels, they often face limitations in efficiency and scalability. AWDIT addresses these challenges by offering a highly-efficient and provably optimal tester for weak isolation levels, significantly improving upon the state of the art \[[1](http://arxiv.org/abs/2504.02344)\].

**References:**

1. Boosting End-to-End Database Isolation Checking via Mini-Transactions [http://arxiv.org/abs/2504.02344]
2. Plume: Efficient and Complete Black-Box Checking of Weak Isolation Levels [https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add]
3. Reasoning about Weak Isolation Levels in Separation Logic [http://arxiv.org/abs/2501.14421]
4. MonkeyDB: Effectively Testing Correctness against Weak Isolation Levels [http://arxiv.org/abs/2103.02830]
5. MonkeyDB: effectively testing correctness under weak isolation levels [https://www.semanticscholar.org/paper/615ff2896b52bee2cbfd64ced324106a29b73397]
6. Viper: A Fast Snapshot Isolation Checker [https://www.semanticscholar.org/paper/9f96a48d2bc0e77004b32960495685be6c301c63]
7. Performance of Short-Commit in Extreme Database Environment [http://arxiv.org/abs/1105.5951]
8. On the complexity of checking transactional consistency [http://arxiv.org/abs/1908.04509]
9. Efficient Database Generation for Data-Driven Security Assessment of Power Systems [http://arxiv.org/abs/1806.01074]
