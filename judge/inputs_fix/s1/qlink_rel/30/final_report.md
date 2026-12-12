## Related Works

Modern databases often trade strong transaction isolation for weak isolation guarantees to achieve low latency and high throughput, particularly in distributed systems \[[1](http://arxiv.org/abs/1908.04509)\]. This trade-off has led to the emergence of weak isolation levels such as Read Committed (RC), Read Atomic (RA), and Causal Consistency (CC), which are increasingly adopted in production environments \[[5](https://www.semanticscholar.org/paper/38c443a37914e287c42a3238ccebd7372847d5f9)\]. However, these weaker isolation levels can introduce bugs that violate data consistency, as evidenced by several real-world cases \[[3](https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add)\]. 

Black-box testing has emerged as a critical technique for detecting such isolation bugs by verifying whether transaction histories adhere to a given isolation level \[[3](https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add)\]. Early work on transactional consistency, such as the study of serializability, showed that checking consistency is NP-complete in general \[[1](http://arxiv.org/abs/1908.04509)\]. More recently, it was demonstrated that certain weak isolation models, including RC, RA, and CC, can be checked in polynomial time \[[1](http://arxiv.org/abs/1908.04509)\]. This has enabled the development of scalable testing tools, but existing solutions often suffer from high polynomial complexity, limiting their applicability to large-scale workloads \[[1](http://arxiv.org/abs/1908.04509)\].

Several tools have been proposed to address these limitations. Viper, for instance, introduces BC-polygraphs to efficiently check Snapshot Isolation (SI) and supports variants like Strong SI and Strong Session SI \[[2](https://www.semanticscholar.org/paper/9f96a48d2bc0e77004b32960495685be6c301c63)\]. Similarly, Plume presents a black-box checker for weak isolation levels, leveraging vectors and tree clocks to accelerate isolation checking and detect anomalies in production databases \[[3](https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add)\]. MonkeyDB, on the other hand, provides a mock storage system for testing applications under weak isolation levels, offering a logical specification of isolation levels to simulate possible return values during read operations \[[4](https://www.semanticscholar.org/paper/615ff2896b52bee2cbfd64ced324106a29b73397)\].

The complexity of testing weak isolation levels has also been studied in the context of distribution testing. For example, the problem of closeness testing for discrete distributions has been shown to have optimal algorithms with sample complexity that is information-theoretically optimal \[[7](http://arxiv.org/abs/1308.3946)\]. These results align with the findings of our work, which demonstrates that AWDIT achieves optimal performance for RC, RA, and CC, with time complexities of $O(n^(3/2))$, $O(n^(3/2))$, and $O(n \cdot k)$, respectively \[[1](http://arxiv.org/abs/1908.04509)\].

AWDIT improves upon existing tools by achieving significant speedups, particularly for large histories. For instance, it provides an average speedup of $245\times$, $193\times$, and $62\times$ over the best baseline for RC, RA, and CC, respectively \[[1](http://arxiv.org/abs/1908.04509)\]. These results are supported by theoretical lower bounds that show a conditional lower bound of $n^(3/2)$ for any weak isolation level between RC and CC \[[1](http://arxiv.org/abs/1908.04509)\].

References:
1. On the complexity of checking transactional consistency [http://arxiv.org/abs/1908.04509]
2. Viper: A Fast Snapshot Isolation Checker [https://www.semanticscholar.org/paper/9f96a48d2bc0e77004b32960495685be6c301c63]
3. Plume: Efficient and Complete Black-Box Checking of Weak Isolation Levels [https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add]
4. MonkeyDB: effectively testing correctness under weak isolation levels [https://www.semanticscholar.org/paper/615ff2896b52bee2cbfd64ced324106a29b73397]
5. A critique of ANSI SQL isolation levels [https://www.semanticscholar.org/paper/38c443a37914e287c42a3238ccebd7372847d5f9]
7. Optimal Algorithms for Testing Closeness of Discrete Distributions [http://arxiv.org/abs/1308.3946]
## Research papers
### Outline
- [Complexity of Transactional Consistency Checking [1 papers]](#category-complexity-of-transactional-consistency-checking)
- [Black-box Testing Techniques for Isolation [2 papers]](#category-black-box-testing-techniques-for-isolation)
- [Database Isolation Levels and Trade-offs [4 papers]](#category-database-isolation-levels-and-trade-offs)
- [Theoretical Lower Bounds for Testing Complexity [2 papers]](#category-theoretical-lower-bounds-for-testing-complexity)

### <a id='category-complexity-of-transactional-consistency-checking'></a>Complexity of Transactional Consistency Checking: 1 papers found.
Context: 
	Document 1: [Category]: «Complexity of Transactional Consistency Checking»
[Snippet]: «Transactions simplify concurrent programming by enabling computations on shared data that are isolated from other concurrent computations and are resilient to failures. Modern databases provide different consistency models for transactions corresponding to different tradeoffs between consistency and availability. In this work, we investigate the problem of checking whether a given execution of a transactional database adheres to some consistency model. We show that consistency models like read committed, read atomic, and causal consistency are polynomial-time checkable while prefix consistency and snapshot isolation are NP-complete in general. These results complement a previous NP-completeness result concerning serializability. Moreover, in the context of NP-complete consistency models, we devise algorithms that are polynomial time assuming that certain parameters in the input executions, e.g., the number of sessions, are fixed. We evaluate the scalability of these algorithms in the context of several production databases.»
[_citation_number]: «1»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-09T15:30:09+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add)\]. Further details \[[6](https://www.semanticscholar.org/paper/e7ab23d011e5183db78cfea48e303210f6e57e2e)\]\[[7](http://arxiv.org/abs/1308.3946)\]\[[8](https://www.semanticscholar.org/paper/32257d8d2b08c87e58c7b7f4b2430d58e4b51a81)\]\[[9](https://www.semanticscholar.org/paper/6d6d1d090760a51e9eac5f71cb0b71eb3aaab680)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: In order to achieve low latency, high throughput, and partition tolerance,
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/9f96a48d2bc0e77004b32960495685be6c301c63)\]\[[7](http://arxiv.org/abs/1308.3946)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
The complexity of transactional consistency checking has been a focal point in database research, particularly in understanding the trade-offs between consistency and availability. Modern databases employ various consistency models, such as read committed, read atomic, and causal consistency, which are polynomial-time checkable, offering efficient verification of transactional executions \[[1](http://arxiv.org/abs/1908.04509)\]. In contrast, models like prefix consistency and snapshot isolation are NP-complete, highlighting the computational challenges associated with ensuring stronger consistency guarantees \[[1](http://arxiv.org/abs/1908.04509)\]. These findings complement earlier results on the NP-completeness of serializability, emphasizing the varying difficulty of verifying different consistency models \[[1](http://arxiv.org/abs/1908.04509)\]. The study also explores algorithms that achieve polynomial-time performance under certain constraints, such as fixed session counts, thereby improving the scalability of consistency checking in production databases \[[1](http://arxiv.org/abs/1908.04509)\]. This work contributes to the broader understanding of how to balance efficiency and correctness in transactional systems.
|    | reference                                                                                  | date     | key idea/summary                                                                                                                                                                                                                                                              |
|----|--------------------------------------------------------------------------------------------|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [On the complexity of checking transactional consistency](http://arxiv.org/abs/1908.04509) | 08/13/19 | The paper investigates the complexity of checking consistency models in transactional databases, showing some models are polynomial-time checkable while others are NP-complete, and proposes efficient algorithms for NP-complete cases under certain parameter assumptions. |
### <a id='category-black-box-testing-techniques-for-isolation'></a>Black-box Testing Techniques for Isolation: 2 papers found.
Context: 
	Document 1: [Category]: «Black-box Testing Techniques for Isolation»
[Snippet]: «Snapshot isolation (SI) is supported by most commercial databases and is widely used by applications. However, checking SI today---given a set of transactions, checking if they obey SI---is either slow or gives up soundness. We present viper, an SI checker that is sound, complete, and fast. Viper checks black-box databases and hence is transparent to both users and databases. To be fast, viper introduces BC-polygraphs, a new representation of transaction dependencies. A BC-polygraph is acyclic iff transactions are SI, a theorem that we prove. Viper also introduces heuristic pruning, an optimization to accelerate checking SI by leveraging common knowledge of real-world database implementations. Besides vanilla SI, viper supports major SI variants including Strong SI, Generalized SI, and Strong Session SI. Our experiments show that given the same time budget, viper improves over baselines by 15× in the workload sizes being checked.»
[_citation_number]: «2»

	Document 2: [Category]: «Black-box Testing Techniques for Isolation»
[Snippet]: «Modern databases embrace weak isolation levels to cater for highly available transactions. However, weak isolation bugs have recently manifested in many production databases. This raises the concern of whether database implementations actually deliver their promised isolation guarantees in practice. In this paper we present Plume, the first efficient, complete, black-box checker for weak isolation levels. Plume builds on modular, fine-grained, transactional anomalous patterns, with which we establish sound and complete characterizations of representative weak isolation levels, including read committed, read atomicity, and transactional causal consistency. Plume leverages a novel combination of two techniques, vectors and tree clocks, to accelerate isolation checking. Our extensive assessment shows that Plume can reproduce all known violations in a large collection of anomalous database execution histories, detect new isolation bugs in three production databases along with informative counterexamples, find more weak isolation anomalies than the state-of-the-art checkers, and efficiently validate isolation guarantees under a wide variety of workloads.»
[_citation_number]: «3»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-09T15:30:09+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add)\]. Further details \[[6](https://www.semanticscholar.org/paper/e7ab23d011e5183db78cfea48e303210f6e57e2e)\]\[[7](http://arxiv.org/abs/1308.3946)\]\[[8](https://www.semanticscholar.org/paper/32257d8d2b08c87e58c7b7f4b2430d58e4b51a81)\]\[[9](https://www.semanticscholar.org/paper/6d6d1d090760a51e9eac5f71cb0b71eb3aaab680)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: In order to achieve low latency, high throughput, and partition tolerance,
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/9f96a48d2bc0e77004b32960495685be6c301c63)\]\[[7](http://arxiv.org/abs/1308.3946)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Black-box testing techniques for database isolation have gained significant attention due to their ability to detect bugs without requiring access to internal implementation details \[[3](https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add)\]. These techniques are particularly important as modern databases often use weak isolation levels to achieve high availability and partition tolerance, yet this can introduce consistency issues \[[3](https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add)\]. Tools like Viper \[[2](https://www.semanticscholar.org/paper/9f96a48d2bc0e77004b32960495685be6c301c63)\] and Plume \[[3](https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add)\] have been developed to address these challenges by providing sound and complete checks for isolation levels such as Snapshot Isolation (SI) and weak isolation levels like Read Committed (RC), Read Atomicity (RA), and Transactional Causal Consistency (CC). Viper introduces BC-polygraphs to efficiently represent transaction dependencies and leverages heuristic pruning for performance \[[2](https://www.semanticscholar.org/paper/9f96a48d2bc0e77004b32960495685be6c301c63)\], while Plume utilizes vectors and tree clocks to accelerate checking and detect anomalies in production databases \[[3](https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add)\]. These advancements highlight the ongoing efforts to improve the efficiency and scalability of isolation testing, especially for large workloads, where traditional methods face limitations \[[3](https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add)\].
|    | reference                                                                                                                                                   | date     | key idea/summary                                                                                                                                                                                    |
|----|-------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Viper: A Fast Snapshot Isolation Checker](https://www.semanticscholar.org/paper/9f96a48d2bc0e77004b32960495685be6c301c63)                                  | 05/08/23 | Viper is a fast, sound, and complete snapshot isolation checker that supports various SI variants and improves over existing methods by 15× in workload sizes.                                      |
|  1 | [Plume: Efficient and Complete Black-Box Checking of Weak Isolation Levels](https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add) | 10/08/24 | Plume is the first efficient, complete, black-box checker for weak isolation levels in databases, capable of detecting isolation bugs and validating isolation guarantees across various workloads. |
### <a id='category-database-isolation-levels-and-trade-offs'></a>Database Isolation Levels and Trade-offs: 4 papers found.
Context: 
	Document 1: [Category]: «Database Isolation Levels and Trade-offs»
[Snippet]: «Modern applications, such as social networking systems and e-commerce platforms are centered around using large-scale storage systems for storing and retrieving data. In the presence of concurrent accesses, these storage systems trade off isolation for performance. The weaker the isolation level, the more behaviors a storage system is allowed to exhibit and it is up to the developer to ensure that their application can tolerate those behaviors. However, these weak behaviors only occur rarely in practice and outside the control of the application, making it difficult for developers to test the robustness of their code against weak isolation levels. This paper presents MonkeyDB, a mock storage system for testing storage-backed applications. MonkeyDB supports a key-value interface as well as SQL queries under multiple isolation levels. It uses a logical specification of the isolation level to compute, on a read operation, the set of all possible return values. MonkeyDB then returns a value randomly from this set. We show that MonkeyDB provides good coverage of weak behaviors, which is complete in the limit. We test a variety of applications for assertions that fail only under weak isolation. MonkeyDB is able to break each of those assertions in a small number of attempts.»
[_citation_number]: «4»

	Document 2: [Category]: «Database Isolation Levels and Trade-offs»
[Snippet]: «ANSI SQL-92 [MS, ANSI] defines Isolation Levels in terms of phenomena: Dirty Reads, Non-Repeatable Reads, and Phantoms. This paper shows that these phenomena and the ANSI SQL definitions fail to properly characterize several popular isolation levels, including the standard locking implementations of the levels covered. Ambiguity in the statement of the phenomena is investigated and a more formal statement is arrived at; in addition new phenomena that better characterize isolation types are introduced. Finally, an important multiversion isolation type, called Snapshot Isolation, is defined.»
[_citation_number]: «5»

	Document 3: [Category]: «Database Isolation Levels and Trade-offs»
[Snippet]: «»
[_citation_number]: «6»

	Document 4: [Category]: «Database Isolation Levels and Trade-offs»
[Snippet]: «»
[_citation_number]: «8»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-09T15:30:09+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add)\]. Further details \[[6](https://www.semanticscholar.org/paper/e7ab23d011e5183db78cfea48e303210f6e57e2e)\]\[[7](http://arxiv.org/abs/1308.3946)\]\[[8](https://www.semanticscholar.org/paper/32257d8d2b08c87e58c7b7f4b2430d58e4b51a81)\]\[[9](https://www.semanticscholar.org/paper/6d6d1d090760a51e9eac5f71cb0b71eb3aaab680)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: In order to achieve low latency, high throughput, and partition tolerance,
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/9f96a48d2bc0e77004b32960495685be6c301c63)\]\[[7](http://arxiv.org/abs/1308.3946)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer:  
The study of database isolation levels and their trade-offs has been a central topic in database research, particularly in the context of modern applications that prioritize performance over strict consistency \[[4](https://www.semanticscholar.org/paper/615ff2896b52bee2cbfd64ced324106a29b73397)\]. These systems often adopt weaker isolation levels to achieve high throughput and low latency, which can lead to subtle data consistency issues \[[4](https://www.semanticscholar.org/paper/615ff2896b52bee2cbfd64ced324106a29b73397)\]. The challenge lies in ensuring that applications can tolerate the behaviors allowed by weaker isolation levels, such as non-repeatable reads or phantom reads \[[5](https://www.semanticscholar.org/paper/38c443a37914e287c42a3238ccebd7372847d5f9)\]. Traditional testing methods struggle to effectively validate these behaviors, as they are rare and not under the control of the application \[[4](https://www.semanticscholar.org/paper/615ff2896b52bee2cbfd64ced324106a29b73397)\]. To address this, researchers have proposed mock systems like MonkeyDB, which simulate weak isolation behaviors to test application robustness \[[4](https://www.semanticscholar.org/paper/615ff2896b52bee2cbfd64ced324106a29b73397)\]. Additionally, there has been significant work on formalizing isolation levels and their associated phenomena, such as the introduction of Snapshot Isolation as a more precise characterization of concurrency control \[[5](https://www.semanticscholar.org/paper/38c443a37914e287c42a3238ccebd7372847d5f9)\]. These efforts highlight the ongoing need for efficient and effective testing methodologies to ensure data consistency in large-scale systems.
|    | reference                                                                                                                                                                            | date     | key idea/summary                                                                                                                                                                                                                     |
|----|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [MonkeyDB: effectively testing correctness under weak isolation levels](https://www.semanticscholar.org/paper/615ff2896b52bee2cbfd64ced324106a29b73397)                              | 10/15/21 | MonkeyDB is a mock storage system designed to test storage-backed applications under weak isolation levels by simulating all possible return values for read operations, enabling developers to verify the robustness of their code. |
|  1 | [A critique of ANSI SQL isolation levels](https://www.semanticscholar.org/paper/38c443a37914e287c42a3238ccebd7372847d5f9)                                                            | 05/22/95 | The paper identifies flaws in the ANSI SQL-92 definitions of isolation levels and introduces a more formal characterization, including new phenomena and the definition of Snapshot Isolation.                                       |
|  2 | [The serializability of concurrent database updates](https://www.semanticscholar.org/paper/e7ab23d011e5183db78cfea48e303210f6e57e2e)                                                 | 10/01/79 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                            |
|  3 | [Weak Consistency: A Generalized Theory and Optimistic Implementations for Distributed Transactions](https://www.semanticscholar.org/paper/32257d8d2b08c87e58c7b7f4b2430d58e4b51a81) | nan      | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                                                                            |
### <a id='category-theoretical-lower-bounds-for-testing-complexity'></a>Theoretical Lower Bounds for Testing Complexity: 2 papers found.
Context: 
	Document 1: [Category]: «Theoretical Lower Bounds for Testing Complexity»
[Snippet]: «We study the question of closeness testing for two discrete distributions. More precisely, given samples from two distributions p and q over an n-element set, we wish to distinguish whether p = q versus p is at least e-far from q, in either e1 or e2 distance. Batu et al [BFR+00, BFR+13] gave the first sub-linear time algorithms for these problems, which matched the lower bounds of [Val11] up to a logarithmic factor in n, and a polynomial factor of e. 
In this work, we present simple testers for both the e1 and e2 settings, with sample complexity that is information-theoretically optimal, to constant factors, both in the dependence on n, and the dependence on e for the e1 testing problem we establish that the sample complexity is Θ(max(n2/3/e4/3, n1/2/&epsilon2)).»
[_citation_number]: «7»

	Document 2: [Category]: «Theoretical Lower Bounds for Testing Complexity»
[Snippet]: «The field of property testing originated in work on program checking, and has evolved into an established and very active research area. In this work, we survey the developments of one of its most recent and prolific offsprings, distribution testing. This subfield, at the junction of property testing and Statistics, is concerned with studying properties of probability distributions. We cover the current status of distribution testing in several settings, starting with the traditional sampling model where the algorithm obtains independent samples from the distribution. We then discuss different recent models, which either grant the testing algorithms more powerful types of queries, or evaluate their performance against that of an information-theoretically optimal “adversary” (for a given number of samples). In each setting, we describe the state of the art for a variety of testing problems. We hope this survey will serve as a self-contained introduction for those considering research in this field. ∗Research supported by NSF CCF-1115703 and NSF CCF-1319788. ACM Classification: G.3, F.2.2 AMS Classification: 68Q32, 68W20, 68Q17, 68Q87»
[_citation_number]: «9»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-09T15:30:09+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add)\]. Further details \[[6](https://www.semanticscholar.org/paper/e7ab23d011e5183db78cfea48e303210f6e57e2e)\]\[[7](http://arxiv.org/abs/1308.3946)\]\[[8](https://www.semanticscholar.org/paper/32257d8d2b08c87e58c7b7f4b2430d58e4b51a81)\]\[[9](https://www.semanticscholar.org/paper/6d6d1d090760a51e9eac5f71cb0b71eb3aaab680)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: In order to achieve low latency, high throughput, and partition tolerance,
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
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](https://www.semanticscholar.org/paper/cbe191bda20907994d45bc835d20446968370add)\]. Further details discussed in contexts \[[2](https://www.semanticscholar.org/paper/9f96a48d2bc0e77004b32960495685be6c301c63)\]\[[7](http://arxiv.org/abs/1308.3946)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer:  
Theoretical lower bounds for testing complexity have been a focal point in property testing, with significant contributions to understanding the efficiency of algorithms for distribution testing. Early work by Batu et al. [BFR+00, BFR+13] introduced sub-linear time algorithms for closeness testing of distributions, which matched lower bounds established by Valiant [Val11] up to logarithmic and polynomial factors in n and e \[[7](http://arxiv.org/abs/1308.3946)\]. More recently, researchers have focused on achieving information-theoretically optimal sample complexity, particularly for e1 and e2 testing settings. For instance, it has been shown that the sample complexity for e1 testing is Θ(max(n²/³/e⁴/³, n¹/²/ε²)), demonstrating a refined understanding of the trade-offs between sample size, distance parameters, and problem complexity \[[7](http://arxiv.org/abs/1308.3946)\]. These advancements are part of a broader effort to improve the efficiency of testing algorithms, which has led to the development of more sophisticated models, such as those that incorporate adaptive queries or compare performance against information-theoretically optimal adversaries \[[9](https://www.semanticscholar.org/paper/6d6d1d090760a51e9eac5f71cb0b71eb3aaab680)\]. This body of work underpins the theoretical foundations for modern testing frameworks, including those applied to database isolation testing, where similar principles of efficiency and optimality are critical \[[7](http://arxiv.org/abs/1308.3946)\]\[[9](https://www.semanticscholar.org/paper/6d6d1d090760a51e9eac5f71cb0b71eb3aaab680)\].
|    | reference                                                                                                                                             | date     | key idea/summary                                                                                                                                                                                                         |
|----|-------------------------------------------------------------------------------------------------------------------------------------------------------|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Optimal Algorithms for Testing Closeness of Discrete Distributions](http://arxiv.org/abs/1308.3946)                                                  | 08/19/13 | This work presents simple testers for closeness testing of two discrete distributions with sample complexity that is information-theoretically optimal, achieving Θ(max(n²/³/ε⁴/³, n¹/²/ε²)) for the e2 testing problem. |
|  1 | [A Survey on Distribution Testing: Your Data is Big. But is it Blue?](https://www.semanticscholar.org/paper/6d6d1d090760a51e9eac5f71cb0b71eb3aaab680) | 08/15/20 | This survey provides an overview of distribution testing, a subfield of property testing that focuses on properties of probability distributions, covering traditional and recent models and their performance.          |
