## Related Works

Differential privacy (DP) has become the de facto standard for privacy-preserving data analysis, offering rigorous mathematical guarantees against privacy breaches \[[1](http://arxiv.org/abs/2406.18940)\]. However, its implementation is vulnerable to malicious behaviors by servers, particularly in distributed settings, where servers may sample noise from incorrect distributions or generate correlated noise while appearing to follow established protocols \[[1](http://arxiv.org/abs/2406.18940)\]. These vulnerabilities have been explored in several prior works.

Several studies have focused on improving the utility of DP mechanisms while maintaining privacy guarantees. For instance, \[[17](http://arxiv.org/abs/2410.18404)\] introduces Bayesian Coordinate Differential Privacy (BCDP), which enables feature-specific privacy quantification, improving performance of downstream tasks without compromising privacy. Similarly, \[[20](http://arxiv.org/abs/1807.11317)\] proposes utility-optimized local differential privacy (ULDP) mechanisms that provide equivalent privacy guarantees to LDP only for sensitive data, thereby reducing unnecessary obfuscation and improving utility.

The problem of malicious server behavior has also been addressed in the context of local differential privacy (LDP). \[[4](http://arxiv.org/abs/2104.06569)\] shows that LDP is vulnerable to malicious clients who can perform both input and output manipulation attacks, and proposes verifiable randomization mechanisms to prevent such attacks. \[[10](http://arxiv.org/abs/1911.02046)\] further explores data poisoning attacks on LDP protocols, where attackers inject fake users to skew the results of frequency estimation and heavy hitter identification tasks. These attacks highlight the need for robust verification mechanisms to ensure correct execution of DP protocols.

To address these challenges, \[[1](http://arxiv.org/abs/2406.18940)\] proposes a novel definition called Verifiable Distributed Differential Privacy (VDDP), which incorporates additional verification mechanisms to ensure that servers correctly execute DP protocols. This work also explores the relationship between zero-knowledge proofs (ZKP) and DP, demonstrating that while ZKPs are sufficient for achieving DP under verifiability requirements, they are not necessary. This insight is crucial for designing efficient and practical verification mechanisms.

In terms of efficient mechanisms, \[[1](http://arxiv.org/abs/2406.18940)\] introduces two novel and efficient VDDP-compliant mechanisms. The first is the Verifiable Distributed Discrete Laplacian Mechanism (VDDLM), which offers up to $4 \times 10^5$x improvement in proof generation efficiency with only 0.1–0.2x error compared to the previous state-of-the-art verifiable differentially private mechanism. The second is an improved solution to Verifiable Randomized Response (VRR) under local DP, achieving up to a 5000x reduction in communication costs and the verifier's overhead. These mechanisms are designed to be both efficient and practical, making them suitable for real-world deployment.

Other works have also explored the verification of DP mechanisms. \[[13](http://arxiv.org/abs/1903.12254)\] introduces shadow execution as a new proof technique for verifying differential privacy with minimal programmer annotations. \[[19](http://arxiv.org/abs/2412.01671)\] presents SampCert, a comprehensive, mechanized foundation for executable implementations of differential privacy, offering formally verified implementations of Laplace and Gaussian sampling algorithms. These works highlight the importance of formal verification in ensuring the correctness of DP implementations.

In summary, while many prior works have focused on improving the utility of DP mechanisms and addressing malicious behaviors, \[[1](http://arxiv.org/abs/2406.18940)\] makes a significant contribution by introducing VDDP and efficient verification mechanisms that address these challenges in a distributed setting.

References  
\[[1](http://arxiv.org/abs/2406.18940)\] Efficient Verifiable Differential Privacy with Input Authenticity in the Local and Shuffle Model  
\[[2](http://arxiv.org/abs/2208.09011)\] Interactive Proofs For Differential Privacy  
\[[3](http://arxiv.org/abs/2409.10667)\] Benchmarking Secure Sampling Protocols for Differential Privacy  
\[[4](http://arxiv.org/abs/2104.06569)\] Preventing Manipulation Attack in Local Differential Privacy using Verifiable Randomization Mechanism  
\[[5](http://arxiv.org/abs/2404.15686)\] Noise Variance Optimization in Differential Privacy: A Game-Theoretic Approach Through Per-Instance Differential Privacy  
\[[6](https://www.semanticscholar.org/paper/e40f49994b0d5122e2c45ee04e38defb973a9d52)\] Conservative or liberal? Personalized differential privacy  
\[[7](http://arxiv.org/abs/1907.00782)\] Collecting and Analyzing Multidimensional Data with Local Differential Privacy  
\[[8](http://arxiv.org/abs/1607.08228)\] LightDP: towards automating differential privacy proofs  
\[[9](http://arxiv.org/abs/2202.06053)\] Local Differential Privacy for Federated Learning in Industrial Settings  
\[[10](http://arxiv.org/abs/1911.02046)\] Data Poisoning Attacks to Local Differential Privacy Protocols  
\[[11](http://arxiv.org/abs/2204.01102)\] Formal Privacy for Partially Private Data  
\[[12](http://arxiv.org/abs/1909.01917)\] Differentially Private SQL with Bounded User Contribution  
\[[13](http://arxiv.org/abs/1903.12254)\] Proving differential privacy with shadow execution  
\[[14](https://www.semanticscholar.org/paper/ac8be9c934d6ff9ae095ebde81c8d3a57f7b918d)\] Cryptϵ: Crypto-Assisted Differential Privacy on Untrusted Servers  
\[[15](http://arxiv.org/abs/2003.13922)\] Towards Effective Differential Privacy Communication for Users’ Data Sharing Decision and Comprehension  
\[[16](http://arxiv.org/abs/2112.05307)\] Are We There Yet? Timing and Floating-Point Attacks on Differential Privacy Systems  
\[[17](http://arxiv.org/abs/2410.18404)\] Enhancing Feature-Specific Data Protection via Bayesian Coordinate Differential Privacy  
\[[18](http://arxiv.org/abs/2203.10323)\] Differential Private Discrete Noise-Adding Mechanism: Conditions, Properties, and Optimization  
\[[19](http://arxiv.org/abs/2412.01671)\] Verified Foundations for Differential Privacy  
\[[20](http://arxiv.org/abs/1807.11317)\] Utility-Optimized Local Differential Privacy Mechanisms for Distribution Estimation  
\[[21](http://arxiv.org/abs/1207.4305)\] Differentially Private Filtering
