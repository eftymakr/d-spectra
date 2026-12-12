## Related Works

Modern databases often trade strong transaction isolation for weak isolation guarantees to achieve low latency and high throughput, particularly in distributed and partition-tolerant systems \[[1](http://arxiv.org/abs/2504.02344)\]. This trade-off has led to the emergence of isolation bugs that violate data-consistency contracts, necessitating robust testing methodologies \[[1](http://arxiv.org/abs/2504.02344)\]. Black-box testing has emerged as a prominent technique for detecting such bugs by verifying whether transaction histories adhere to prescribed isolation levels \[[1](http://arxiv.org/abs/2504.02344)\].

Several studies have explored the complexity of isolation testing. Testing strong isolation levels has been shown to be NP-complete, which restricts the scalability of testing tools \[[1](http://arxiv.org/abs/2504.02344)\]. However, recent research has demonstrated that weak isolation levels can be tested in polynomial time, significantly improving the scalability of testing tools \[[1](http://arxiv.org/abs/2504.02344)\]. Despite these advances, existing testers often exhibit large polynomial complexity, limiting their applicability to moderate-sized workloads \[[1](http://arxiv.org/abs/2504.02344)\].

The work in \[[2](http://arxiv.org/abs/2501.14421)\] formalizes three weak isolation levels—read uncommitted, read committed, and snapshot isolation—using separation logic. This formalization allows for the specification of isolation guarantees independent of the underlying transaction library implementation, providing a foundation for verifying weak isolation levels in real-world systems. The paper also demonstrates that snapshot isolation implies read committed, and read committed implies read uncommitted, offering a hierarchical understanding of weak isolation levels \[[2](http://arxiv.org/abs/2501.14421)\].

In \[[3](http://arxiv.org/abs/2103.02830)\], the authors introduce MonkeyDB, a mock storage system designed to test storage-backed applications against weak isolation levels. MonkeyDB uses a logical specification of the isolation level to compute all possible return values for read operations and randomly selects one, thereby simulating the rare but critical behaviors of weak isolation. This approach enables developers to test the robustness of their applications against these behaviors, which are difficult to reproduce in traditional testing environments \[[3](http://arxiv.org/abs/2103.02830)\].

The paper \[[4](http://arxiv.org/abs/1105.5951)\] introduces the Short-Commit protocol, aimed at reducing transaction commitment costs and improving performance in extreme database environments. This protocol is non-blocking and offers lower latency compared to traditional two-phase commit protocols, making it suitable for high-throughput systems \[[4](http://arxiv.org/abs/1105.5951)\].

In \[[5](http://arxiv.org/abs/1806.01074)\], an efficient algorithm is proposed for generating large-scale databases used in security assessment of power systems. This method leverages convex relaxation techniques and complex network theory to reduce the search space, significantly decreasing computation time. This work is relevant to the broader context of efficient database generation and testing \[[5](http://arxiv.org/abs/1806.01074)\].

The paper \[[6](http://arxiv.org/abs/2304.12671)\] presents a specification-based approach for evaluating test adequacy in database applications. It models the system specification, including the database structure and user interface, and applies a decision coverage criterion to derive test requirements. This approach ensures that test cases are designed to detect faults in the procedural code of the implementation \[[6](http://arxiv.org/abs/2304.12671)\].

Finally, \[[7](http://arxiv.org/abs/2007.09895)\] studies distribution testing in the conditional sampling model, focusing on tolerant uniformity and identity testing. The results provide improved query complexity bounds, which are relevant to the broader field of database testing and verification \[[7](http://arxiv.org/abs/2007.09895)\].

References:
1. \[[1](http://arxiv.org/abs/2504.02344)\] Boosting End-to-End Database Isolation Checking via Mini-Transactions [http://arxiv.org/abs/2504.02344]
2. \[[2](http://arxiv.org/abs/2501.14421)\] Reasoning about Weak Isolation Levels in Separation Logic [http://arxiv.org/abs/2501.14421]
3. \[[3](http://arxiv.org/abs/2103.02830)\] MonkeyDB: Effectively Testing Correctness against Weak Isolation Levels [http://arxiv.org/abs/2103.02830]
4. \[[4](http://arxiv.org/abs/1105.5951)\] Performance of Short-Commit in Extreme Database Environment [http://arxiv.org/abs/1105.5951]
5. \[[5](http://arxiv.org/abs/1806.01074)\] Efficient Database Generation for Data-Driven Security Assessment of Power Systems [http://arxiv.org/abs/1806.01074]
6. \[[6](http://arxiv.org/abs/2304.12671)\] Test Adequacy Evaluation for the User-database Interaction: A Specification-Based Approach [http://arxiv.org/abs/2304.12671]
7. \[[7](http://arxiv.org/abs/2007.09895)\] Tolerant Distribution Testing in the Conditional Sampling Model [http://arxiv.org/abs/2007.09895]
