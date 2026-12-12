## Related Works

Federated unlearning has emerged as a critical research area in response to the "right to be forgotten" legislation, which mandates that users can request the removal of their data from machine learning models \[[1](http://arxiv.org/abs/2203.07320)\]. This has spurred the development of unlearning techniques that aim to remove the influence of specific data points or clients from a trained model without requiring full retraining \[[2](https://www.semanticscholar.org/paper/eadeffdec9fac8fd7f9aea732ca410eb082b7dcf)\]. Existing approaches vary in their methods and efficiency, with some focusing on retraining from scratch \[[3](http://arxiv.org/abs/2310.20448)\], while others propose more efficient strategies that leverage historical parameter updates or model calibration \[[4](http://arxiv.org/abs/2207.05521)\].

Several studies have explored federated unlearning in the context of privacy-preserving machine learning. For example, \[[5](http://arxiv.org/abs/2201.09441)\] introduces a method that uses knowledge distillation to remove a client's contribution without requiring access to their data. This approach is particularly useful in scenarios where clients are unwilling or unable to share their training data. Similarly, \[[6](https://www.semanticscholar.org/paper/39da2d48f2132b919405e3bb6df6ece44ac6e15a)\] proposes a technique that eliminates the influence of a client by subtracting accumulated historical updates from the model, enabling efficient unlearning without retraining. This method is especially relevant in federated learning settings where data is distributed across multiple clients.

Another line of research focuses on the challenges of verifying the effectiveness of unlearning. \[[7](https://www.semanticscholar.org/paper/06edb1f6eadb6c141d720fcca4c854578dc5d670)\] introduces a framework called VeriFi, which allows for systematic analysis of federated unlearning and quantifies its impact. This is crucial because unlearning itself may not be sufficient to implement the right to be forgotten unless the effect can be independently verified \[[8](http://arxiv.org/abs/2205.12709)\]. VeriFi enables clients to verify the unlearning effect through local checks, ensuring that the model no longer retains the influence of the revoked data \[[9](http://arxiv.org/abs/2209.02299)\].

Efforts have also been made to improve the efficiency of federated unlearning. \[[10](http://arxiv.org/abs/2401.05146)\] proposes a method that reduces the computational overhead by using a lightweight auxiliary unlearning module integrated into the learning process. This approach eliminates the need for additional time-consuming steps, making it well-suited for federated learning environments. Additionally, \[[11](https://www.semanticscholar.org/paper/a52c3ec7325e81bd87fdf8d74bf9acfd1e1ffe5f)\] introduces a framework that enables multiple clients to perform unlearning tasks concurrently, supporting various levels of granularity, including individual data samples, specific classes, and even at the client level.

While these methods have shown promise, they often face challenges related to privacy and information leakage. \[[12](http://arxiv.org/abs/2210.10958)\] highlights that unlearning can leave imprints of the data in the model, potentially leading to unintended privacy risks. This has led to the development of privacy-preserving techniques such as \[[13](http://arxiv.org/abs/2110.11794)\], which uses two-party computation to ensure that client data remains confidential during the unlearning process.

In summary, the field of federated unlearning is rapidly evolving, with a growing body of research addressing the challenges of efficiency, verification, and privacy. These studies provide a foundation for further exploration into the practical implementation of unlearning in federated learning systems.

References:
1. \[[1](http://arxiv.org/abs/2203.07320)\] [Context] Document 1
2. \[[2](https://www.semanticscholar.org/paper/eadeffdec9fac8fd7f9aea732ca410eb082b7dcf)\] [Context] Document 2
3. \[[3](http://arxiv.org/abs/2310.20448)\] [Context] Document 4
4. \[[4](http://arxiv.org/abs/2207.05521)\] [Context] Document 5
5. \[[5](http://arxiv.org/abs/2201.09441)\] [Context] Document 6
6. \[[6](https://www.semanticscholar.org/paper/39da2d48f2132b919405e3bb6df6ece44ac6e15a)\] [Context] Document 7
7. \[[7](https://www.semanticscholar.org/paper/06edb1f6eadb6c141d720fcca4c854578dc5d670)\] [Context] Document 8
8. \[[8](http://arxiv.org/abs/2205.12709)\] [Context] Document 11
9. \[[9](http://arxiv.org/abs/2209.02299)\] [Context] Document 24
10. \[[10](http://arxiv.org/abs/2401.05146)\] [Context] Document 25
11. \[[11](https://www.semanticscholar.org/paper/a52c3ec7325e81bd87fdf8d74bf9acfd1e1ffe5f)\] [Context] Document 26
