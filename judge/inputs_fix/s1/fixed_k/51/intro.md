## Related Works

Federated unlearning has emerged as a critical research area in the context of privacy-preserving machine learning, particularly in response to the "right to be forgotten" regulation \[[1](http://arxiv.org/abs/2412.19069)\]. This concept is especially relevant in federated learning (FL), where models are trained across decentralized data sources without sharing raw data \[[2](http://arxiv.org/abs/2401.05146)\]. In federated online learning to rank (FOLTR), the challenge of unlearning becomes even more complex due to the continuous nature of model updates and the need to preserve privacy while optimizing search results based on implicit feedback \[[3](http://arxiv.org/abs/2310.20448)\].

Recent studies have highlighted the limitations of existing unlearning methods, particularly in terms of evaluation practices. Most prior work has relied on single evaluation metrics, which may not comprehensively capture the success of unlearning \[[4](http://arxiv.org/abs/2310.19218)\]. This has led to calls for more rigorous evaluation frameworks that can assess both under-unlearning and over-unlearning scenarios \[[5](http://arxiv.org/abs/2406.03078)\]. Our work builds on these insights by introducing a set of adapted and newly proposed evaluation metrics to rigorously assess the effectiveness of unlearning strategies in FOLTR \[[6](http://arxiv.org/abs/2403.02437)\].

Several approaches have been proposed to enable efficient and secure federated unlearning. For example, FedEraser \[[7](http://arxiv.org/abs/2308.12502)\] introduces a method that reconstructs an unlearned model by leveraging historical parameter updates stored at the central server, significantly reducing the time required for unlearning compared to retraining from scratch. Similarly, the VeriFi framework \[[8](http://arxiv.org/abs/2306.02216)\] introduces a systematic way to verify the unlearning effect, allowing users to independently confirm that their data has been removed from the global model. This is particularly important in FL, where unlearning effects can be canceled out by contributions from other participants \[[9](http://arxiv.org/abs/2012.13891)\].

In addition to verification, there has been growing interest in the efficiency and scalability of unlearning methods. The FedAU framework \[[10](http://arxiv.org/abs/2205.12709)\] incorporates a lightweight auxiliary unlearning module into the learning process, enabling efficient and effective unlearning without requiring additional time-consuming steps. This approach supports unlearning at various levels of granularity, including individual data samples and entire clients \[[11](http://arxiv.org/abs/2405.17462)\]. Another notable contribution is the FATS framework \[[12](http://arxiv.org/abs/2207.05521)\], which introduces a TV-stable FL algorithm that enables exact federated unlearning with communication efficiency and provable guarantees. This framework ensures that the unlearned model is statistically indistinguishable from the one trained without the deleted data \[[13](http://arxiv.org/abs/2405.15474)\].

The importance of fairness in unlearning has also been recognized, with recent work proposing fair machine unlearning methods that maintain fairness performance while efficiently unlearning data instances \[[14](http://arxiv.org/abs/2410.09947)\]. Additionally, there has been research on label unlearning in vertical federated learning (VFL), where labels play a dual role as both inputs and sensitive information \[[15](http://arxiv.org/abs/2502.20709)\]. These studies highlight the growing complexity of unlearning in different FL settings and the need for tailored solutions that address specific challenges.

In summary, while significant progress has been made in federated unlearning, there remains a need for more comprehensive evaluation frameworks, efficient unlearning strategies, and methods that address fairness and verification. Our work contributes to this body of research by providing a rigorous assessment of unlearning strategies in the context of FOLTR, offering insights into optimizing unlearning to balance data privacy and system performance \[[16](http://arxiv.org/abs/2210.16424)\].

1. \[[1](http://arxiv.org/abs/2412.19069)\] https://arxiv.org/abs/2401.05146  
2. \[[2](http://arxiv.org/abs/2401.05146)\] https://arxiv.org/abs/2403.02437  
3. \[[3](http://arxiv.org/abs/2310.20448)\] https://arxiv.org/abs/2412.19069  
4. \[[4](http://arxiv.org/abs/2310.19218)\] https://arxiv.org/abs/2401.05146  
5. \[[5](http://arxiv.org/abs/2406.03078)\] https://arxiv.org/abs/2403.02437  
6. \[[6](http://arxiv.org/abs/2403.02437)\] https://arxiv.org/abs/2412.19069  
7. \[[7](http://arxiv.org/abs/2308.12502)\] https://arxiv.org/abs/2012.13891  
8. \[[8](http://arxiv.org/abs/2306.02216)\] https://arxiv.org/abs/2205.12709  
9. \[[9](http://arxiv.org/abs/2012.13891)\] https://arxiv.org/abs/2205.12709  
10. \[[10](http://arxiv.org/abs/2205.12709)\] https://arxiv.org/abs/2405.15474  
11. \[[11](http://arxiv.org/abs/2405.17462)\] https://arxiv.org/abs/2405.15474  
12. \[[12](http://arxiv.org/abs/2207.05521)\] https://arxiv.org/abs/2401.11018  
13. \[[13](http://arxiv.org/abs/2405.15474)\] https://arxiv.org/abs/2401.11018  
14. \[[14](http://arxiv.org/abs/2410.09947)\] https://arxiv.org/abs/2307.14754  
15. \[[15](http://arxiv.org/abs/2502.20709)\] https://arxiv.org/abs/2410.10922  
16. \[[16](http://arxiv.org/abs/2210.16424)\] https://arxiv.org/abs/2412.19069
