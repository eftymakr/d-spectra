## Related Works

Deep sequential recommendation models have seen significant advancements, with a focus on capturing the dynamic nature of user interactions. Early approaches such as Markov Chains (MCs) and Recurrent Neural Networks (RNNs) were widely used for sequential modeling \[[4](http://arxiv.org/abs/1808.09781)\]. However, these methods often struggle with capturing long-term dependencies and handling sparse data effectively \[[4](http://arxiv.org/abs/1808.09781)\]. More recently, self-attention based models, such as SASRec, have emerged as a powerful alternative, leveraging attention mechanisms to capture both short-term and long-term dependencies in user behavior \[[4](http://arxiv.org/abs/1808.09781)\]. Despite their success, these models typically assume a fixed sequence structure and do not explicitly model the temporal intervals between interactions \[[1](https://www.semanticscholar.org/paper/9c7a455b1e48d01a99e58e884a6c1acb75074ad0)\].

To address the limitations of traditional models, several works have introduced time-aware mechanisms. TiSASRec explicitly models the timestamps of interactions within a sequential modeling framework, incorporating both the absolute positions of items and the time intervals between them \[[1](https://www.semanticscholar.org/paper/9c7a455b1e48d01a99e58e884a6c1acb75074ad0)\]. Similarly, MEANTIME proposes a mixture of attention mechanisms with multi-temporal embeddings to better capture the temporal dynamics of user behavior \[[2](http://arxiv.org/abs/2008.08273)\]. These models aim to improve the modeling of temporal information, which is often overlooked in standard self-attention approaches \[[2](http://arxiv.org/abs/2008.08273)\].

Efficiency remains a critical concern for attention-based models, especially when dealing with long sequences. Mamba4Rec introduces a selective state space model (SSM) to achieve linear complexity, enabling efficient processing of long behavior sequences while maintaining model performance \[[3](http://arxiv.org/abs/2403.03900)\]. This approach is inspired by the success of SSMs in control theory, which are designed to model and control dynamic systems with high efficiency \[[3](http://arxiv.org/abs/2403.03900)\]. EchoMamba4Rec further enhances this by integrating bi-directional processing with spectral filtering, allowing for more accurate modeling of complex user interaction patterns \[[15](http://arxiv.org/abs/2406.02638)\].

Another challenge in sequential recommendation is the modeling of diverse user preferences and interaction patterns. The Hierarchical Attention Network (HAN) addresses this by incorporating both long-term and short-term preferences, allowing for more nuanced modeling of user behavior \[[6](https://www.semanticscholar.org/paper/0b42168f22713c48d8b0ce3bc8f680d347184d88)\]. Similarly, the Multi-Order Attentive Ranking Model (MARank) unifies individual- and union-level item interactions, providing a more comprehensive understanding of user preferences \[[23](https://www.semanticscholar.org/paper/0763d8f5aefd4a41d264a5392b4f4076761e2d2f)\]. These models demonstrate the importance of capturing both local and global patterns in user behavior.

Recent works have also focused on improving the robustness and generalization of sequential recommendation models. Contrastive learning approaches, such as CL4SRec, leverage self-supervision signals derived from user behavior sequences to enhance the quality of user representations \[[21](https://www.semanticscholar.org/paper/a8f2764a76772ab957b31f5d7bb88527d46fbdc8)\]. This is particularly useful in addressing data sparsity issues, which are common in real-world recommendation scenarios \[[21](https://www.semanticscholar.org/paper/a8f2764a76772ab957b31f5d7bb88527d46fbdc8)\].

In summary, the field of sequential recommendation has evolved significantly, with a growing emphasis on modeling temporal dynamics, improving efficiency, and capturing diverse user preferences. The proposed STAR-Rec model builds upon these advancements by combining preference-aware attention with state-space modeling through a sequence-level mixture-of-experts framework \[[1](https://www.semanticscholar.org/paper/9c7a455b1e48d01a99e58e884a6c1acb75074ad0)\].

References:
1. \[[1](https://www.semanticscholar.org/paper/9c7a455b1e48d01a99e58e884a6c1acb75074ad0)\] Time Interval Aware Self-Attention for Sequential Recommendation
2. \[[2](http://arxiv.org/abs/2008.08273)\] MEANTIME: Mixture of Attention Mechanisms with Multi-temporal Embeddings for Sequential Recommendation
3. \[[3](http://arxiv.org/abs/2403.03900)\] Mamba4Rec: Towards Efficient Sequential Recommendation with Selective State Space Models
4. \[[4](http://arxiv.org/abs/1808.09781)\] Self-Attentive Sequential Recommendation
5. \[[5](http://arxiv.org/abs/2008.07873)\] S3-Rec: Self-Supervised Learning for Sequential Recommendation with Mutual Information Maximization
6. \[[6](https://www.semanticscholar.org/paper/0b42168f22713c48d8b0ce3bc8f680d347184d88)\] Sequential Recommender System based on Hierarchical Attention Networks
7. \[[7](http://arxiv.org/abs/2109.05261)\] CauseRec: Counterfactual User Sequence Synthesis for Sequential Recommendation
8. \[[8](http://arxiv.org/abs/2105.14060)\] Rethinking Lifelong Sequential Recommendation with Incremental Multi-Interest Attention
9. \[[9](http://arxiv.org/abs/2411.01537)\] LinRec: Linear Attention Mechanism for Long-term Sequential Recommender Systems
10. \[[10](https://www.semanticscholar.org/paper/455e11bde14967fc76d87d4649d821d2f27c3055)\] Category-aware Collaborative Sequential Recommendation
11. \[[11](http://arxiv.org/abs/2110.05730)\] Contrastive Learning for Representation Degeneration Problem in Sequential Recommendation
12. \[[12](http://arxiv.org/abs/2206.05941)\] Towards Universal Sequence Representation Learning for Recommender Systems
13. \[[13](http://arxiv.org/abs/2106.14226)\] Sequential Recommendation with Graph Neural Networks
14. \[[14](https://www.semanticscholar.org/paper/656670a2f0b632a41eae8b20e28d1f80ec12b697)\] ARERec: Attentive Local Interaction Model for Sequential Recommendation
15. \[[15](http://arxiv.org/abs/2406.02638)\] EchoMamba4Rec: Harmonizing Bidirectional State Space Models with Spectral Filtering for Advanced Sequential Recommendation
16. \[[16](http://arxiv.org/abs/2012.03323)\] KATRec: Knowledge Aware aTtentive Sequential Recommendations
17. \[[17](http://arxiv.org/abs/2409.01192)\] SSD4Rec: A Structured State Space Duality Model for Efficient Sequential Recommendation
18. \[[18](https://www.semanticscholar.org/paper/5aed438fecf702ead9c0cddfa9a80bd00cff0138)\] SSE-PT: Sequential Recommendation Via Personalized Transformer
19. \[[19](http://arxiv.org/abs/1707.02410)\] Translation-based Recommendation
20. \[[20](http://arxiv.org/abs/2201.06035)\] Sequential Recommendation via Stochastic Self-Attention
21. \[[21](https://www.semanticscholar.org/paper/a8f2764a76772ab957b31f5d7bb88527d46fbdc8)\] Contrastive Learning for Sequential Recommendation
22. \[[22](http://arxiv.org/abs/2308.09419)\] Attention Calibration for Transformer-based Sequential Recommendation
23. \[[23](https://www.semanticscholar.org/paper/0763d8f5aefd4a41d264a5392b4f4076761e2d2f)\] Multi-Order Attentive Ranking Model for Sequential Recommendation
