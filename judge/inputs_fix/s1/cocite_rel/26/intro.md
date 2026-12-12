## Related Works

Differential privacy (DP) has been widely studied and implemented in various contexts, particularly in distributed systems where data is collected from multiple users. Early work on DP focused on the central model, where a trusted server collects and processes data while ensuring privacy \[[18](https://www.semanticscholar.org/paper/e4ce10063cd25447dcde75c2d9ce327446ced952)\]. However, the local model, where each user perturbs their data before sending it to the server, has gained popularity due to its inherent privacy guarantees without requiring trust in the data collector \[[17](http://arxiv.org/abs/1808.01394)\]. Despite these advantages, local DP protocols are vulnerable to manipulation attacks, where malicious users can alter their outputs to skew the aggregated results \[[6](http://arxiv.org/abs/1911.02046)\]. 

Several studies have explored the vulnerabilities of local DP protocols. For instance, \[[6](http://arxiv.org/abs/1911.02046)\] highlights that attackers can inject fake users and send crafted data to manipulate frequency estimates or identify heavy hitters. This type of attack, known as data poisoning, has prompted the development of countermeasures, though their effectiveness varies \[[6](http://arxiv.org/abs/1911.02046)\]. Similarly, \[[1](http://arxiv.org/abs/2104.06569)\] shows that LDP is susceptible to output-manipulation attacks, where attackers can control the estimations by exploiting the normalization process in the LDP protocol. To mitigate these issues, \[[1](http://arxiv.org/abs/2104.06569)\] proposes a verifiable randomization mechanism that allows the data collector to verify the correctness of the randomization process, thereby preventing malicious data providers from compromising the protocol.

The shuffled model of differential privacy has also emerged as a promising approach that combines the benefits of both local and central models. By introducing an anonymous channel that permutes user messages, the shuffled model achieves higher accuracy than the local model while avoiding the need for a trusted server \[[17](http://arxiv.org/abs/1808.01394)\]. This model has been further analyzed to establish its theoretical limits and practical feasibility \[[12](http://arxiv.org/abs/1911.06879)\]. Additionally, \[[13](http://arxiv.org/abs/2107.11839)\] provides a comprehensive survey of shuffle protocols and their separation from the local and central models, highlighting the potential for improved accuracy and privacy.

To address the limitations of traditional DP mechanisms, several works have introduced novel techniques. For example, \[[19](http://arxiv.org/abs/2102.06387)\] proposes the distributed discrete Gaussian mechanism for federated learning, which allows for accurate model training while preserving privacy through secure aggregation. This approach discretizes data and adds noise before aggregation, balancing communication, privacy, and accuracy. Similarly, \[[20](http://arxiv.org/abs/2208.09011)\] introduces interactive proofs for DP, enabling verifiable DP counting queries that ensure the correctness of the results without revealing the underlying randomness. This concept is closely related to the idea of verifiable distributed differential privacy (VDDP) proposed in this work, which incorporates verification mechanisms to ensure the faithful execution of DP protocols \[[20](http://arxiv.org/abs/2208.09011)\].

In summary, the literature on DP has evolved to address the challenges of privacy in distributed settings, with a focus on improving both security and utility. The proposed VDDP framework builds upon these advancements by integrating verification mechanisms and leveraging zero-knowledge proofs to ensure the integrity of DP protocols \[[20](http://arxiv.org/abs/2208.09011)\].

References:  
\[[1](http://arxiv.org/abs/2104.06569)\] Preventing Manipulation Attack in Local Differential Privacy using Verifiable Randomization Mechanism  
\[[2](http://arxiv.org/abs/1909.09630)\] Manipulation Attacks in Local Differential Privacy  
\[[3](http://arxiv.org/abs/1811.12469)\] Amplification by Shuffling: From Local to Central Differential Privacy via Anonymity  
\[[4](http://arxiv.org/abs/2004.00010)\] The Discrete Gaussian for Differential Privacy  
\[[5](https://www.semanticscholar.org/paper/85983d70db7bef99103c3833793f503c18445546)\] Differential Privacy  
\[[6](http://arxiv.org/abs/1911.02046)\] Data Poisoning Attacks to Local Differential Privacy Protocols  
\[[7](http://arxiv.org/abs/1712.01524)\] Collecting Telemetry Data Privately  
\[[8](http://arxiv.org/abs/1607.00133)\] Deep Learning with Differential Privacy  
\[[9](https://www.semanticscholar.org/paper/0023582fde36430c7e3ae81611a14e558c8f4bae)\] The Algorithmic Foundations of Differential Privacy  
\[[10](https://www.semanticscholar.org/paper/3f70dc09f979b102c010d4bb500ceb09f18e3b17)\] Our Data, Ourselves: Privacy Via Distributed Noise Generation  
\[[11](http://arxiv.org/abs/1905.08320)\] Locally Differentially Private Frequency Estimation with Consistency  
\[[12](http://arxiv.org/abs/1911.06879)\] Separating Local & Shuffled Differential Privacy via Histograms  
\[[13](http://arxiv.org/abs/2107.11839)\] Differential Privacy in the Shuffle Model: A Survey of Separations  
\[[14](http://arxiv.org/abs/0803.0924)\] What Can We Learn Privately?  
\[[15](https://www.semanticscholar.org/paper/2f0ab8040034e128175d424616b504d22cac485c)\] Composable and versatile privacy via truncated CDP  
\[[16](https://www.semanticscholar.org/paper/ac8be9c934d6ff9ae095ebde81c8d3a57f7b918d)\] Cryptϵ: Crypto-Assisted Differential Privacy on Untrusted Servers  
\[[17](http://arxiv.org/abs/1808.01394)\] Distributed Differential Privacy via Shuffling  
\[[18](https://www.semanticscholar.org/paper/e4ce10063cd25447dcde75c2d9ce327446ced952)\] Calibrating Noise to Sensitivity in Private Data Analysis  
\[[19](http://arxiv.org/abs/2102.06387)\] The Distributed Discrete Gaussian Mechanism for Federated Learning with Secure Aggregation  
\[[20](http://arxiv.org/abs/2208.09011)\] Interactive Proofs For Differentially Private Counting
