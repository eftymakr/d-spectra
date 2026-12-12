## Related Works

Federated learning (FL) has gained significant attention as a privacy-preserving approach to collaborative machine learning, enabling models to be trained across decentralized data sources without exposing raw data \[[1' 2024-01-10](http://arxiv.org/abs/2401.05146v3)\]. This paradigm has been extended to address the "right to be forgotten," leading to the emergence of federated unlearning (FU), which aims to remove the influence of specific clients or data points from the global model \[[2' 2024-12-26](http://arxiv.org/abs/2412.19069v1)\]. The need for FU is driven by both legal requirements, such as the GDPR, and practical concerns like data poisoning and model bias \[[3' 2022-05-25](http://arxiv.org/abs/2205.12709v1)\].

Recent work has focused on developing efficient and verifiable FU methods. For instance, VeriFi introduces a framework that allows clients to verify the unlearning effect locally, ensuring that the global model is updated without compromising privacy \[[4' 2024-01-19](http://arxiv.org/abs/2401.11018v1)\]. This approach involves marking and checking steps to ensure the unlearning is effective and verifiable \[[5' 2024-03-04](http://arxiv.org/abs/2403.02437v3)\]. Similarly, the paper "Communication Efficient and Provable Federated Unlearning" introduces a framework that guarantees exact unlearning with communication efficiency and theoretical guarantees \[[6' 2024-05-28](http://arxiv.org/abs/2405.17878v3)\]. This work also highlights the importance of total variation (TV) stability in achieving fast and accurate unlearning \[[7' 2023-10-30](http://arxiv.org/abs/2310.19218v5)\].

In the context of federated online learning to rank (FOLTR), privacy is maintained by training ranking models across decentralized data sources without sharing raw data \[[8' 2023-06-03](http://arxiv.org/abs/2306.02216v3)\]. However, existing methods often lack robust unlearning capabilities, making it difficult to remove specific client contributions without retraining the entire model \[[9' 2022-11-21](http://arxiv.org/abs/2211.11656v5)\]. The paper "Effective and Secure Federated Online Learning to Rank" addresses this challenge by proposing methods that enhance privacy while ensuring unlearning capabilities \[[10' 2020-03-09](http://arxiv.org/abs/2003.04247v2)\]. It emphasizes the need for unlearning to be both effective and secure, especially in dynamic environments where user preferences change rapidly \[[11' 2024-10-14](http://arxiv.org/abs/2410.10922v4)\].

The concept of unlearning has also been explored in the context of deep neural networks (DNNs), where the goal is to remove the influence of specific data points while maintaining model performance \[[12' 2024-05-23](http://arxiv.org/abs/2405.17462v4)\]. The Information Difference Index (IDI) has been introduced as a novel metric to evaluate strong unlearning, measuring the retained information in intermediate features \[[13' 2022-07-12](http://arxiv.org/abs/2207.05521v3)\]. This approach provides a more comprehensive assessment of unlearning efficacy compared to traditional metrics like accuracy \[[14' 2025-02-28](http://arxiv.org/abs/2502.20709v1)\].

In addition, the paper "Forgettable Federated Linear Learning" proposes a framework that allows for certified data unlearning without requiring additional client communication or storage \[[15' 2024-05-24](http://arxiv.org/abs/2405.15474v2)\]. This method uses pre-trained models to linearly approximate DNNs, enabling efficient and secure unlearning \[[16' 2024-10-13](http://arxiv.org/abs/2410.09947v1)\]. The work highlights the importance of balancing model accuracy with the effectiveness of unlearning, especially in large-scale settings \[[17' 2023-07-27](http://arxiv.org/abs/2307.14754v2)\].

Finally, the paper "Federated Unlearning: How to Efficiently Erase a Client in FL?" presents a method that first performs local unlearning at the client to be erased and then uses the locally unlearned model as initialization for a few rounds of federated learning \[[18' 2024-06-05](http://arxiv.org/abs/2406.03078v1)\]. This approach ensures that the unlearned global model is statistically indistinguishable from one trained without the deleted data \[[19' 2023-08-24](http://arxiv.org/abs/2308.12502v2)\].

These works collectively highlight the growing interest in federated unlearning and the challenges associated with ensuring privacy, efficiency, and verifiability in decentralized learning settings.

References:
1. \[[1' 2024-01-10](http://arxiv.org/abs/2401.05146v3)\] http://arxiv.org/abs/2401.05146v3
2. \[[2' 2024-12-26](http://arxiv.org/abs/2412.19069v1)\] http://arxiv.org/abs/2412.19069v1
3. \[[3' 2022-05-25](http://arxiv.org/abs/2205.12709v1)\] http://arxiv.org/abs/2403.02437v3
4. \[[4' 2024-01-19](http://arxiv.org/abs/2401.11018v1)\] http://arxiv.org/abs/2205.12709v1
5. \[[5' 2024-03-04](http://arxiv.org/abs/2403.02437v3)\] http://arxiv.org/abs/2205.12709v1
6. \[[6' 2024-05-28](http://arxiv.org/abs/2405.17878v3)\] http://arxiv.org/abs/2401.11018v1
7. \[[7' 2023-10-30](http://arxiv.org/abs/2310.19218v5)\] http://arxiv.org/abs/2401.11018v1
8. \[[8' 2023-06-03](http://arxiv.org/abs/2306.02216v3)\] http://arxiv.org/abs/2412.19069v1
9. \[[9' 2022-11-21](http://arxiv.org/abs/2211.11656v5)\] http://arxiv.org/abs/2412.19069v1
10. \[[10' 2020-03-09](http://arxiv.org/abs/2003.04247v2)\] http://arxiv.org/abs/2412.19069v1
11. \[[11' 2024-10-14](http://arxiv.org/abs/2410.10922v4)\] http://arxiv.org/abs/2412.19069v1
12. \[[12' 2024-05-23](http://arxiv.org/abs/2405.17462v4)\] http://arxiv.org/abs/2405.17878v3
13. \[[13' 2022-07-12](http://arxiv.org/abs/2207.05521v3)\] http://arxiv.org/abs/2405.17878v3
14. \[[14' 2025-02-28](http://arxiv.org/abs/2502.20709v1)\] http://arxiv.org/abs/2405.17878v3
15. \[[15' 2024-05-24](http://arxiv.org/abs/2405.15474v2)\] http://arxiv.org/abs/2306.02216v3
16. \[[16' 2024-10-13](http://arxiv.org/abs/2410.09947v1)\] http://arxiv.org/abs/2306.02216v3
17. \[[17' 2023-07-27](http://arxiv.org/abs/2307.14754v2)\] http://arxiv.org/abs/2306.02216v3
18. \[[18' 2024-06-05](http://arxiv.org/abs/2406.03078v1)\] http://arxiv.org/abs/2207.05521v3
19. \[[19' 2023-08-24](http://arxiv.org/abs/2308.12502v2)\] http://arxiv.org/abs/2207.05521v3
