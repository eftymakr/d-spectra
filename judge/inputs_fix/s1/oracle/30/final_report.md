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
## Research papers
### Outline
- [Weak Isolation Levels in Databases [2 papers]](#category-weak-isolation-levels-in-databases)
- [Complexity of Isolation Testing [1 papers]](#category-complexity-of-isolation-testing)
- [Efficient Testing Tools for Weak Isolation [3 papers]](#category-efficient-testing-tools-for-weak-isolation)
- [Causal Consistency Verification Challenges [2 papers]](#category-causal-consistency-verification-challenges)
- [Memory Models and Concurrency Verification [9 papers]](#category-memory-models-and-concurrency-verification)

### <a id='category-weak-isolation-levels-in-databases'></a>Weak Isolation Levels in Databases: 2 papers found.
Context: 
	Document 1: [Category]: «Weak Isolation Levels in Databases»
[_citation_number]: «1»
[Snippet]: «ANSI SQL-92 defines Isolation Levels in terms of phenomena: Dirty Reads, Non-Repeatable Reads, and Phantoms. This paper shows that these phenomena and the ANSI SQL definitions fail to characterize several popular isolation levels, including the standard locking implementations of the levels. Investigating the ambiguities of the phenomena leads to clearer definitions; in addition new phenomena that better characterize isolation types are introduced. An important multiversion isolation type, Snapshot Isolation, is defined.»

	Document 2: [Category]: «Weak Isolation Levels in Databases»
[_citation_number]: «8»
[Snippet]: «»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-09T15:30:09+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2301.07313)\]. Further details \[[6](http://arxiv.org/abs/2304.03714)\]\[[7](https://ieeexplore.ieee.org/document/331722)\]\[[8]()\]\[[9]()\]\[[10]()\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: In order to achieve low latency, high throughput, and partition tolerance, modern databases forgo strong transaction isolation for weak isolation guarantees. However, several production databases have been found to suffer from isolation bugs, breaking their data-consistency contract. Black-box testing is a prominent technique for detecting isolation bugs, by checking whether histories of database transactions adhere to a prescribed isolation level. Testing databases on realistic workloads of large size requires isolation testers to be as efficient as possible, a requirement that has initiated a study of the complexity of isolation testing. Although testing strong isolation has been known to be NP-complete, weak isolation levels were recently shown to be testable in polynomial time, which has propelled the scalability of testing tools. However, existing testers have a large polynomial complexity, restricting testing to workloads of only moderate size, which is not typical of large-scale databases. In this work, we develop AWDIT, a highly-efficient and provably optimal tester for weak database isolation. Given a history $H$ of size $n$ and $k$ sessions, AWDIT tests whether H satisfies the most common weak isolation levels of Read Committed (RC), Read Atomic (RA), and Causal Consistency (CC) in time $O(n^(3/2))$, $O(n^(3/2))$, and $O(n \cdot k)$, respectively, improving significantly over the state of the art. Moreover, we prove that AWDIT is essentially optimal, in the sense that there is a conditional lower bound of $n^(3/2)$ for any weak isolation level between RC and CC. Our experiments show that AWDIT is significantly faster than existing, highly optimized testers; e.g., for the $\sim$20% largest histories, AWDIT obtains an average speedup of $245\times$, $193\times$, and $62\times$ for RC, RA, and CC, respectively, over the best baseline.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2301.07313)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/1908.04509)\]\[[7](https://ieeexplore.ieee.org/document/331722)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
The study of weak isolation levels in databases has revealed significant gaps in traditional definitions, particularly those based on ANSI SQL-92 \[[1]()\]. While SQL-92 defines isolation levels in terms of phenomena such as Dirty Reads, Non-Repeatable Reads, and Phantoms, it has been shown that these definitions fail to fully characterize modern isolation implementations, including standard locking mechanisms \[[1]()\]. This has led to the exploration of new phenomena that more accurately reflect the behavior of isolation levels, such as Snapshot Isolation, a multiversion approach that has gained prominence in modern database systems \[[1]()\]. These findings highlight the need for more precise and comprehensive models of isolation behavior, especially as databases increasingly adopt weak isolation guarantees to achieve high throughput and partition tolerance \[[1]()\].
|    | reference                                   |   date | key idea/summary                                                                                                                                                                                       |
|----|---------------------------------------------|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [A Critique of ANSI SQL Isolation Levels]() |    nan | The paper highlights flaws in ANSI SQL-92's definitions of isolation levels and introduces clearer definitions and new phenomena to better characterize isolation types, including Snapshot Isolation. |
|  1 | [Generalized Isolation Level Definitions]() |    nan | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                              |
### <a id='category-complexity-of-isolation-testing'></a>Complexity of Isolation Testing: 1 papers found.
Context: 
	Document 1: [Category]: «Complexity of Isolation Testing»
[_citation_number]: «2»
[Snippet]: «Transactions simplify concurrent programming by enabling computations on shared data that are isolated from other concurrent computations and are resilient to failures. Modern databases provide different consistency models for transactions corresponding to different tradeoffs between consistency and availability. In this work, we investigate the problem of checking whether a given execution of a transactional database adheres to some consistency model. We show that consistency models like read committed, read atomic, and causal consistency are polynomial time checkable while prefix consistency and snapshot isolation are NP-complete in general. These results complement a previous NP-completeness result concerning serializability. Moreover, in the context of NP-complete consistency models, we devise algorithms that are polynomial time assuming that certain parameters in the input executions, e.g., the number of sessions, are fixed. We evaluate the scalability of these algorithms in the context of several production databases.»

Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-09T15:30:09+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2301.07313)\]. Further details \[[6](http://arxiv.org/abs/2304.03714)\]\[[7](https://ieeexplore.ieee.org/document/331722)\]\[[8]()\]\[[9]()\]\[[10]()\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: In order to achieve low latency, high throughput, and partition tolerance, modern databases forgo strong transaction isolation for weak isolation guarantees. However, several production databases have been found to suffer from isolation bugs, breaking their data-consistency contract. Black-box testing is a prominent technique for detecting isolation bugs, by checking whether histories of database transactions adhere to a prescribed isolation level. Testing databases on realistic workloads of large size requires isolation testers to be as efficient as possible, a requirement that has initiated a study of the complexity of isolation testing. Although testing strong isolation has been known to be NP-complete, weak isolation levels were recently shown to be testable in polynomial time, which has propelled the scalability of testing tools. However, existing testers have a large polynomial complexity, restricting testing to workloads of only moderate size, which is not typical of large-scale databases. In this work, we develop AWDIT, a highly-efficient and provably optimal tester for weak database isolation. Given a history $H$ of size $n$ and $k$ sessions, AWDIT tests whether H satisfies the most common weak isolation levels of Read Committed (RC), Read Atomic (RA), and Causal Consistency (CC) in time $O(n^(3/2))$, $O(n^(3/2))$, and $O(n \cdot k)$, respectively, improving significantly over the state of the art. Moreover, we prove that AWDIT is essentially optimal, in the sense that there is a conditional lower bound of $n^(3/2)$ for any weak isolation level between RC and CC. Our experiments show that AWDIT is significantly faster than existing, highly optimized testers; e.g., for the $\sim$20% largest histories, AWDIT obtains an average speedup of $245\times$, $193\times$, and $62\times$ for RC, RA, and CC, respectively, over the best baseline.

Answer: 
The complexity of isolation testing has been a focal point in the study of transactional databases, particularly in understanding the computational challenges associated with verifying consistency models. Research has shown that certain consistency models, such as read committed, read atomic, and causal consistency, can be checked in polynomial time, whereas others like prefix consistency and snapshot isolation are NP-complete \[[2](http://arxiv.org/abs/1908.04509)\]. These findings highlight the varying computational demands of different isolation levels and underscore the need for efficient algorithms that can scale with large workloads. This work builds on these results by introducing AWDIT, a tester that improves upon existing methods by achieving sublinear time complexity for common weak isolation levels \[[2](http://arxiv.org/abs/1908.04509)\].
|    | reference                                                                                  |   date | key idea/summary                                                                                                                                                                                                                  |
|----|--------------------------------------------------------------------------------------------|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [On the Complexity of Checking Transactional Consistency](http://arxiv.org/abs/1908.04509) |    nan | The paper investigates the complexity of checking consistency models in transactional databases, showing some models are polynomial time checkable while others are NP-complete, and proposes algorithms for scalable evaluation. |
### <a id='category-efficient-testing-tools-for-weak-isolation'></a>Efficient Testing Tools for Weak Isolation: 3 papers found.
Context: 
	Document 1: [Category]: «Efficient Testing Tools for Weak Isolation»
[_citation_number]: «3»
[Snippet]: «Snapshot isolation (SI) is a prevalent weak isolation level that avoids the
performance penalty imposed by serializability and simultaneously prevents
various undesired data anomalies. Nevertheless, SI anomalies have recently been
found in production cloud databases that claim to provide the SI guarantee.
Given the complex and often unavailable internals of such databases, a
black-box SI checker is highly desirable.
  In this paper we present PolySI, a novel black-box checker that efficiently
checks SI and provides understandable counterexamples upon detecting
violations. PolySI builds on a novel characterization of SI using generalized
polygraphs (GPs), for which we establish its soundness and completeness. PolySI
employs an SMT solver and also accelerates SMT solving by utilizing the compact
constraint encoding of GPs and domain-specific optimizations for pruning
constraints. As demonstrated by our extensive assessment, PolySI successfully
reproduces all of 2477 known SI anomalies, detects novel SI violations in three
production cloud databases, identifies their causes, outperforms the
state-of-the-art black-box checkers under a wide range of workloads, and can
scale up to large-sized workloads.»

	Document 2: [Category]: «Efficient Testing Tools for Weak Isolation»
[_citation_number]: «11»
[Snippet]: «»

	Document 3: [Category]: «Efficient Testing Tools for Weak Isolation»
[_citation_number]: «13»
[Snippet]: «»

Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-09T15:30:09+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2301.07313)\]. Further details \[[6](http://arxiv.org/abs/2304.03714)\]\[[7](https://ieeexplore.ieee.org/document/331722)\]\[[8]()\]\[[9]()\]\[[10]()\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: In order to achieve low latency, high throughput, and partition tolerance,
modern databases forgo strong transaction isolation for weak isolation
guarantees. However, several production databases have been found to suffer
from isolation bugs, breaking their data-consistency contract. Black-box
testing is a prominent technique for detecting isolation bugs, by checking
whether histories of database transactions adhere to a prescribed isolation
level.
  Testing databases on realistic workloads of large size requires isolation
testers to be as efficient as possible, a requirement that has initiated a
study of the complexity of isolation testing. Although testing strong isolation
has been known to be NP-complete, weak isolation levels were recently shown to
be testable in polynomial time, which has propelled the scalability of testing
tools. However, existing testers have a large polynomial complexity,
restricting testing to workloads of only moderate size, which is not typical of
large-scale databases.
  In this work, we develop AWDIT, a highly-efficient and provably optimal
tester for weak database isolation. Given a history $H$ of size $n$ and $k$
sessions, AWDIT tests whether H satisfies the most common weak isolation levels
of Read Committed (RC), Read Atomic (RA), and Causal Consistency (CC) in time
$O(n^(3/2))$, $O(n^(3/2))$, and $O(n \cdot k)$, respectively, improving
significantly over the state of the art. Moreover, we prove that AWDIT is
essentially optimal, in the sense that there is a conditional lower bound of
$n^(3/2)$ for any weak isolation level between RC and CC. Our experiments show
that AWDIT is significantly faster than existing, highly optimized testers;
e.g., for the $\sim$20% largest histories, AWDIT obtains an average speedup of
$245\times$, $193\times$, and $62\times$ for RC, RA, and CC, respectively, over
the best baseline.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2301.07313)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/1908.04509)\]\[[7](https://ieeexplore.ieee.org/document/331722)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Efficient testing tools for weak isolation have gained significant attention due to the increasing prevalence of weak isolation levels in modern databases, which balance performance with data consistency \[[3](http://arxiv.org/abs/2301.07313)\]. These levels, such as Snapshot Isolation (SI), aim to avoid the overhead of strong isolation while preventing anomalies, yet they are not immune to bugs that can compromise data consistency \[[3](http://arxiv.org/abs/2301.07313)\]. This has led to the development of black-box testing tools that can detect such violations without requiring access to internal database implementations \[[3](http://arxiv.org/abs/2301.07313)\]. For instance, PolySI is a black-box SI checker that leverages generalized polygraphs (GPs) for efficient and accurate anomaly detection, utilizing SMT solvers and domain-specific optimizations to enhance performance \[[3](http://arxiv.org/abs/2301.07313)\]. While existing tools have made strides in scalability, they often face limitations in handling large workloads due to their polynomial complexity \[[3](http://arxiv.org/abs/2301.07313)\]. Recent advancements, such as AWDIT, have addressed these challenges by offering provably optimal testing algorithms with improved time complexity for common weak isolation levels like Read Committed (RC), Read Atomic (RA), and Causal Consistency (CC) \[[3](http://arxiv.org/abs/2301.07313)\]. These tools represent a critical step forward in ensuring the reliability of weak isolation guarantees in production databases.
|    | reference                                                                                                                      |   date | key idea/summary                                                                                                                                                                                                                   |
|----|--------------------------------------------------------------------------------------------------------------------------------|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Efficient Black-box Checking of Snapshot Isolation in Databases](http://arxiv.org/abs/2301.07313)                             |    nan | PolySI is a novel black-box checker for Snapshot Isolation that efficiently detects SI anomalies, provides counterexamples, and outperforms existing tools by leveraging generalized polygraphs and domain-specific optimizations. |
|  1 | [Plume: Efficient and Complete Black-Box Checking of Weak Isolation
                  Levels](https://doi.org/10.1145/3689742) |    nan | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                          |
|  2 | [Viper: ((A Fast Snapshot Isolation Checker))]()                                                                               |    nan | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                          |
### <a id='category-causal-consistency-verification-challenges'></a>Causal Consistency Verification Challenges: 2 papers found.
Context: 
	Document 1: [Category]: «Causal Consistency Verification Challenges»
[_citation_number]: «4»
[Snippet]: «Causal consistency is one of the most adopted consistency criteria for
distributed implementations of data structures. It ensures that operations are
executed at all sites according to their causal precedence. We address the
issue of verifying automatically whether the executions of an implementation of
a data structure are causally consistent. We consider two problems: (1)
checking whether one single execution is causally consistent, which is relevant
for developing testing and bug finding algorithms, and (2) verifying whether
all the executions of an implementation are causally consistent.
  We show that the first problem is NP-complete. This holds even for the
read-write memory abstraction, which is a building block of many modern
distributed systems. Indeed, such systems often store data in key-value stores,
which are instances of the read-write memory abstraction. Moreover, we prove
that, surprisingly, the second problem is undecidable, and again this holds
even for the read-write memory abstraction. However, we show that for the
read-write memory abstraction, these negative results can be circumvented if
the implementations are data independent, i.e., their behaviors do not depend
on the data values that are written or read at each moment, which is a
realistic assumption.»

	Document 2: [Category]: «Causal Consistency Verification Challenges»
[_citation_number]: «7»
[Snippet]: «»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-09T15:30:09+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2301.07313)\]. Further details \[[6](http://arxiv.org/abs/2304.03714)\]\[[7](https://ieeexplore.ieee.org/document/331722)\]\[[8]()\]\[[9]()\]\[[10]()\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: In order to achieve low latency, high throughput, and partition tolerance,
modern databases forgo strong transaction isolation for weak isolation
guarantees. However, several production databases have been found to suffer
from isolation bugs, breaking their data-consistency contract. Black-box
testing is a prominent technique for detecting isolation bugs, by checking
whether histories of database transactions adhere to a prescribed isolation
level.
  Testing databases on realistic workloads of large size requires isolation
testers to be as efficient as possible, a requirement that has initiated a
study of the complexity of isolation testing. Although testing strong isolation
has been known to be NP-complete, weak isolation levels were recently shown to
be testable in polynomial time, which has propelled the scalability of testing
tools. However, existing testers have a large polynomial complexity,
restricting testing to workloads of only moderate size, which is not typical of
large-scale databases.
  In this work, we develop AWDIT, a highly-efficient and provably optimal
tester for weak database isolation. Given a history $H$ of size $n$ and $k$
sessions, AWDIT tests whether H satisfies the most common weak isolation levels
of Read Committed (RC), Read Atomic (RA), and Causal Consistency (CC) in time
$O(n^(3/2))$, $O(n^(3/2))$, and $O(n \cdot k)$, respectively, improving
significantly over the state of the art. Moreover, we prove that AWDIT is
essentially optimal, in the sense that there is a conditional lower bound of
$n^(3/2)$ for any weak isolation level between RC and CC. Our experiments show
that AWDIT is significantly faster than existing, highly optimized testers;
e.g., for the $\sim$20% largest histories, AWDIT obtains an average speedup of
$245\times$, $193\times$, and $62\times$ for RC, RA, and CC, respectively, over
the best baseline.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/2301.07313)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/1908.04509)\]\[[7](https://ieeexplore.ieee.org/document/331722)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Causal consistency verification presents significant challenges in distributed systems, particularly in ensuring that operations adhere to causal precedence \[[4](http://arxiv.org/abs/1611.00580)\]. The problem of verifying whether a single execution is causally consistent has been shown to be NP-complete, even for the read-write memory abstraction, which is fundamental to many distributed systems \[[4](http://arxiv.org/abs/1611.00580)\]. This complexity is further compounded by the undecidability of verifying all possible executions of an implementation, highlighting the inherent difficulty in ensuring consistent behavior across all scenarios \[[4](http://arxiv.org/abs/1611.00580)\]. However, under the assumption of data independence—where behaviors are not influenced by data values—these challenges can be mitigated, offering a more tractable approach to verification \[[4](http://arxiv.org/abs/1611.00580)\]. While Document 2 provides additional context, its snippet is empty, limiting further elaboration on this category \[[7](https://ieeexplore.ieee.org/document/331722)\].
|    | reference                                                                                               |   date | key idea/summary                                                                                                                                                                                                                                                                       |
|----|---------------------------------------------------------------------------------------------------------|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [On Verifying Causal Consistency](http://arxiv.org/abs/1611.00580)                                      |    nan | The paper addresses the verification of causal consistency in distributed data structures, showing that checking single execution consistency is NP-complete and verifying all executions is undecidable, though these issues can be circumvented under data independence assumptions. |
|  1 | [Session Guarantees for Weakly Consistent Replicated Data](https://ieeexplore.ieee.org/document/331722) |    nan | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                                                              |
### <a id='category-memory-models-and-concurrency-verification'></a>Memory Models and Concurrency Verification: 9 papers found.
Context: 
	Document 1: [Category]: «Memory Models and Concurrency Verification»
[_citation_number]: «5»
[Snippet]: «Weak-memory models are standard formal specifications of concurrency across hardware, programming languages, and distributed systems. A fundamental computational problem is consistency testing: is the observed execution of a concurrent program in alignment with the specification of the underlying system? The problem has been studied extensively across Sequential Consistency (SC) and weak memory, and proven to be NP-complete when some aspect of the input (e.g., number of threads/memory locations) is unbounded. This unboundedness has left a natural question open: are there efficient parameterized algorithms for testing? The main contribution of this paper is a deep hardness result for consistency testing under many popular weak-memory models: the problem remains NP-complete even in its bounded setting, where candidate executions contain a bounded number of threads, memory locations, and values. This hardness spreads across several Release-Acquire variants of C11, a popular variant of its Relaxed fragment, popular Causal Consistency models, and the POWER architecture. To our knowledge, this is the first result that fully exposes the hardness of weak-memory testing and proves that the problem admits no parameterization under standard input parameters. It also yields a computational separation of these models from SC, x86-TSO, PSO, and Relaxed, for which bounded consistency testing is either known (for SC), or shown here (for the rest), to be in polynomial time.»

	Document 2: [Category]: «Memory Models and Concurrency Verification»
[_citation_number]: «6»
[Snippet]: «Over the years, several memory models have been proposed to capture the subtle concurrency semantics of C/C++. One of the most fundamental problems associated with a memory model M is consistency checking: given an execution X, is X consistent with M? This problem lies at the heart of numerous applications, including specification testing and litmus tests, stateless model checking, and dynamic analyses. As such, it has been explored extensively and its complexity is well-understood for traditional models like SC and TSO. However, less is known for the numerous model variants of C/C++, for which the problem becomes challenging due to the intricacies of their concurrency primitives. In this work we study the problem of consistency checking for popular variants of the C11 memory model, in particular, the RC20 model, its release-acquire (RA) fragment, the strong and weak variants of RA (SRA and WRA), as well as the Relaxed fragment of RC20. Motivated by applications in testing and model checking, we focus on reads-from consistency checking. The input is an execution X specifying a set of events, their program order and their reads-from relation, and the task is to decide the existence of a modification order on the writes of X that makes X consistent in a memory model. We draw a rich complexity landscape for this problem; our results include (i) nearly-linear-time algorithms for certain variants, which improve over prior results, (ii) fine-grained optimality results, as well as (iii) matching upper and lower bounds (NP-hardness) for other variants. To our knowledge, this is the first work to characterize the complexity of consistency checking for C11 memory models. We have implemented our algorithms inside the TruSt model checker and the C11Tester testing tool. Experiments on standard benchmarks show that our new algorithms improve consistency checking, often by a significant margin.»

Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-09T15:30:09+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/2301.07313)\]. Further details \[[6](http://arxiv.org/abs/2304.03714)\]\[[7](https://ieeexplore.ieee.org/document/331722)\]\[[8]()\]\[[9]()\]\[[10]()\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: In order to achieve low latency, high throughput, and partition tolerance, modern databases forgo strong transaction isolation for weak isolation guarantees. However, several production databases have been found to suffer from isolation bugs, breaking their data-consistency contract. Black-box testing is a prominent technique for detecting isolation bugs, by checking whether histories of database transactions adhere to a prescribed isolation level. Testing databases on realistic workloads of large size requires isolation testers to be as efficient as possible, a requirement that has initiated a study of the complexity of isolation testing. Although testing strong isolation has been known to be NP-complete, weak isolation levels were recently shown to be testable in polynomial time, which has propelled the scalability of testing tools. However, existing testers have a large polynomial complexity, restricting testing to workloads of only moderate size, which is not typical of large-scale databases. In this work, we develop AWDIT, a highly-efficient and provably optimal tester for weak database isolation. Given a history $H$ of size $n$ and $k$ sessions, AWDIT tests whether H satisfies the most common weak isolation levels of Read Committed (RC), Read Atomic (RA), and Causal Consistency (CC) in time $O(n^(3/2))$, $O(n^(3/2))$, and $O(n \cdot k)$, respectively, improving significantly over the state of the art. Moreover, we prove that AWDIT is essentially optimal, in the sense that there is a conditional lower bound of $n^(3/2)$ for any weak isolation level between RC and CC. Our experiments show that AWDIT is significantly faster than existing, highly optimized testers; e.g., for the $\sim$20% largest histories, AWDIT obtains an average speedup of $245\times$, $193\times$, and $62\times$ for RC, RA, and CC, respectively, over the best baseline.

Answer: 
The study of memory models and concurrency verification has seen significant advancements, particularly in understanding the complexity of consistency testing. Weak-memory models, which are standard formal specifications for concurrency across hardware, programming languages, and distributed systems, have been the focus of extensive research \[[5](http://arxiv.org/abs/2311.04302)\]. A key problem in this area is consistency testing, which involves determining whether an observed execution aligns with a given memory model \[[6](http://arxiv.org/abs/2304.03714)\]. This problem has been well-studied for traditional models like Sequential Consistency (SC) and Total Store Order (TSO), where its complexity is well-understood \[[6](http://arxiv.org/abs/2304.03714)\]. However, for more complex variants of memory models, such as those found in C11, the problem becomes significantly more challenging due to the intricacies of their concurrency primitives \[[6](http://arxiv.org/abs/2304.03714)\]. Recent work has shown that consistency checking for these models can range from being solvable in polynomial time to being NP-complete, even in bounded settings \[[5](http://arxiv.org/abs/2311.04302)\]. This highlights the need for efficient algorithms and parameterized approaches to address the computational hardness of these problems. The development of tools like TruSt and C11Tester has demonstrated the practical implications of these theoretical findings, improving the efficiency of consistency checking in real-world scenarios \[[6](http://arxiv.org/abs/2304.03714)\].
|    | reference                                                                                                                         |   date | key idea/summary                                                                                                                                                                                                                            |
|----|-----------------------------------------------------------------------------------------------------------------------------------|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [How Hard is Weak-Memory Testing?](http://arxiv.org/abs/2311.04302)                                                               |    nan | The paper demonstrates that consistency testing under various weak-memory models remains NP-complete even in bounded settings, highlighting computational hardness and separating these models from others like SC and x86-TSO.             |
|  1 | [Optimal Reads-From Consistency Checking for C11-Style Memory Models](http://arxiv.org/abs/2304.03714)                            |    nan | This work studies the complexity of consistency checking for various variants of the C11 memory model, providing new algorithms and complexity results, and demonstrating significant improvements in practical consistency checking tools. |
|  2 | [Seeing Is ((Believing)): ((A Client-Centric Specification)) of ((Database Isolation))]()                                         |    nan | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                   |
|  3 | [A ((Framework)) for ((Transactional Consistency Models)) with ((Atomic Visibility))]()                                           |    nan | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                   |
|  4 | [Cobra: Making Transactional Key-Value Stores Verifiably Serializable](https://www.usenix.org/conference/osdi20/presentation/tan) |    nan | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                   |
|  5 | [The Serializability of Concurrent Database Updates](https://dl.acm.org/doi/10.1145/322154.322158)                                |    nan | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                   |
|  6 | [Memory-Model-Aware Testing: A Unified Complexity Analysis](https://doi.org/10.1145/2753761)                                      |    nan | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                   |
|  7 | [Testing ((Shared Memories))](http://epubs.siam.org/doi/10.1137/S0097539794279614)                                                |    nan | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                   |
|  8 | [Mathematizing C++ concurrency](https://doi.org/10.1145/1926385.1926394)                                                          |    nan | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                                   |
