## Related Works

Cross-Domain Sequential Recommendation (CDSR) has attracted significant attention due to its ability to alleviate data sparsity and cold-start issues by leveraging sequential interactions across multiple domains \[[1](https://www.semanticscholar.org/paper/e33f51c13728bedeeb54a76b398949a381d6152f)\]. Traditional approaches often rely on overlapping users to transfer knowledge between domains, but this limits their applicability to real-world scenarios where such users are rare \[[5](http://arxiv.org/abs/2410.13588)\]. Moreover, these methods struggle to capture complex transition patterns from mixed behavior sequences \[[5](http://arxiv.org/abs/2410.13588)\]. Recent studies have explored the integration of Large Language Models (LLMs) into CDSR to address these limitations by leveraging their semantic reasoning capabilities \[[15](http://arxiv.org/abs/2209.10163)\].

Several works have attempted to enhance CDSR through the use of LLMs. For instance, \[[1](https://www.semanticscholar.org/paper/e33f51c13728bedeeb54a76b398949a381d6152f)\] proposes LLMCDSR, which employs LLMs to predict pseudo items within single-domain interactions and uses a Collaborative-Textual Contrastive Pre-Training strategy to infuse collaborative information into textual features. This approach aims to improve the generation reliability of LLMs by mitigating hallucination issues. Similarly, \[[15](http://arxiv.org/abs/2209.10163)\] introduces URLLM, which integrates user retrieval and domain grounding into LLMs to improve the alignment of domain-specific knowledge. This method uses a dual-graph sequential model and alignment and contrastive learning techniques to facilitate domain knowledge transfer.

Another line of research focuses on zero-shot sequential recommendation, where models must generalize to unseen domains without additional training \[[14](https://www.semanticscholar.org/paper/756e3e6c0956d1daa19367eb13115151b20eeb7f)\]. \[[14](https://www.semanticscholar.org/paper/756e3e6c0956d1daa19367eb13115151b20eeb7f)\] proposes a semantic bias-aware framework that enhances LLM-based zero-shot sequential recommendation by improving cross-domain alignment at both the item and sequential levels. This includes a generalization loss to align item embeddings across domains while preserving intra-domain diversity. Additionally, \[[14](https://www.semanticscholar.org/paper/756e3e6c0956d1daa19367eb13115151b20eeb7f)\] develops a method to transfer user behavioral patterns by clustering source domain user sequences and applying attention-based aggregation during target domain inference.

In contrast, \[[15](http://arxiv.org/abs/2209.10163)\] explores the use of LLMs for cross-domain recommendation by leveraging their reasoning capabilities and designing prompt-based strategies to improve performance across multiple domain pairs. This work demonstrates that LLMs, when prompted effectively, can outperform state-of-the-art CDSR baselines across various metrics and domain combinations.

Moreover, \[[15](http://arxiv.org/abs/2209.10163)\] investigates the effectiveness of LLMs in cross-domain recommendation by proposing LLM4CDR, a novel pipeline that constructs context-aware prompts using users' purchase history sequences and shared features between source and target domains. This approach shows strong performance, particularly when using LLMs with large parameter sizes and when the source and target domains exhibit smaller domain gaps.

In summary, while existing methods have made strides in addressing the overlap dilemma and transition complexity in CDSR, the integration of LLMs offers a promising direction for improving semantic alignment and cross-domain knowledge transfer. These approaches highlight the potential of LLMs in enhancing CDSR by leveraging their powerful representation and reasoning abilities.

References:  
\[[1](https://www.semanticscholar.org/paper/e33f51c13728bedeeb54a76b398949a381d6152f)\] LLMCDSR: Enhancing Cross-Domain Sequential Recommendation with Large Language Models  
\[[2](http://arxiv.org/abs/2406.03085)\] Exploring User Retrieval Integration towards Large Language Models for Cross-Domain Sequential Recommendation  
\[[3](http://arxiv.org/abs/2401.04971)\] A Survey on Cross-Domain Sequential Recommendation  
\[[4](http://arxiv.org/abs/2501.19232)\] LLM-RecG: A Semantic Bias-Aware Framework for Zero-Shot Sequential Recommendation  
\[[5](http://arxiv.org/abs/2410.13588)\] Cross-Domain Sequential Recommendation via Neural Process  
\[[6](http://arxiv.org/abs/2304.03891)\] Contrastive Cross-Domain Sequential Recommendation  
\[[7](https://www.semanticscholar.org/paper/27670ed18e96550c674e022e284fc5356a7458c2)\] Proxy-Aware Cross-Domain Sequential Recommendation  
\[[8](http://arxiv.org/abs/2411.19862)\] Cross-Domain Recommendation Meets Large Language Models  
\[[9](http://arxiv.org/abs/2503.07761)\] Uncovering Cross-Domain Recommendation Ability of Large Language Models  
\[[10](http://arxiv.org/abs/2405.12473)\] Learning Partially Aligned Item Representation for Cross-Domain Sequential Recommendation  
\[[11](http://arxiv.org/abs/2310.14304)\] One Model for All: Large Language Models Are Domain-Agnostic Recommendation Systems  
\[[12](https://www.semanticscholar.org/paper/96bfe33a2503e960153a934e10be91da4d8b13a6)\] DREAM: Decoupled Representation via Extraction Attention Module and Supervised Contrastive Learning for Cross-Domain Sequential Recommender  
\[[13](https://www.semanticscholar.org/paper/11da511e9baafc1dfdf58a287c1ead787c9345bc)\] Channel-Enhanced Contrastive Cross-Domain Sequential Recommendation  
\[[14](https://www.semanticscholar.org/paper/756e3e6c0956d1daa19367eb13115151b20eeb7f)\] Multi-Domain Sequential Recommendation via Domain Space Learning  
\[[15](http://arxiv.org/abs/2209.10163)\] DDGHM: Dual Dynamic Graph with Hybrid Metric Training for Cross-Domain Sequential Recommendation  
\[[16](https://www.semanticscholar.org/paper/fb369a92e2107b88000eb3511081e5a5c981281e)\] Heterogeneous Graph Transfer Learning for Category-aware Cross-Domain Sequential Recommendation  
\[[17](http://arxiv.org/abs/2311.04760)\] Towards Open-world Cross-Domain Sequential Recommendation: A Model-Agnostic Contrastive Denoising Approach  
\[[18](http://arxiv.org/abs/2304.04218)\] Automated Prompting for Non-Overlapping Cross-Domain Sequential Recommendation  
\[[19](https://www.semanticscholar.org/paper/7768e63d08be5df8ad7295b271d6bb11bc801cc4)\] MIBR: Bridging Domains through Diverse Interests for Cross-Domain Sequential Recommendation  
\[[20](https://www.semanticscholar.org/paper/6dd0605f7de7581c69b4acf0ab78000748a09f3e)\] Cross-Domain Attentive Sequential Recommendations based on General and Current User Preferences (CD-ASR)  
\[[21](http://arxiv.org/abs/2311.04590)\] Rethinking Cross-Domain Sequential Recommendation under Open-World Assumptions  
\[[22](https://www.semanticscholar.org/paper/c13603992b90529918bd170e2f7a10858a340d43)\] A multi-agent reinforcement learning framework for cross-domain sequential recommendation
