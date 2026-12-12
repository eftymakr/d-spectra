## Related Works

Federated Learning (FL) has emerged as a promising paradigm for collaborative machine learning while preserving data privacy \[[1](http://arxiv.org/abs/2504.01921)\]. However, existing FL approaches face significant challenges due to data heterogeneity and client-side computational constraints \[[2](http://arxiv.org/abs/2504.11216)\]. Early works such as FedAvg \[[3](http://arxiv.org/abs/2206.10032)\] and SCAFFOLD \[[4](http://arxiv.org/abs/2011.06393)\] laid the foundation for FL by enabling distributed training without sharing raw data. Despite their success, these methods often fail to account for the heterogeneity of data distribution across clients, leading to suboptimal model performance \[[5](http://arxiv.org/abs/2205.12493)\].

Recent research has focused on addressing data heterogeneity through client selection strategies. For example, FedDiverse \[[6](http://arxiv.org/abs/2207.08187)\] introduces a client selection algorithm that promotes collaboration between clients with complementary data distributions, enhancing model performance while maintaining low communication overhead. Similarly, WAFFLE \[[7](http://arxiv.org/abs/2110.06978)\] leverages stochastic control variates to improve convergence by weighting client contributions based on their proximity to the target model. These methods demonstrate the importance of adaptive client selection in heterogeneous FL settings.

In addition to client selection, several works have explored the use of self-supervised learning in FL to mitigate the lack of labeled data. Hetero-SSFL \[[8](http://arxiv.org/abs/2411.01240)\] proposes a framework that enables self-supervised learning across heterogeneous clients, allowing collaborative representation learning without requiring labeled data. This approach has shown promising results in improving model performance on non-convex objectives. Similarly, FedCor \[[9](http://arxiv.org/abs/2206.05507)\] introduces a correlation-based client selection strategy that significantly improves convergence rates by modeling loss correlations between clients.

Another line of research addresses the issue of data and model heterogeneity in FL. MDH-FL \[[10](http://arxiv.org/abs/2309.14675)\] proposes a method that simultaneously exploits both data and model heterogeneity by using knowledge distillation and symmetric loss to minimize their impact on model performance. This approach has been validated on medical datasets, demonstrating its effectiveness in real-world scenarios. Additionally, FedFN \[[11](http://arxiv.org/abs/2408.09545)\] introduces feature normalization to alleviate data heterogeneity, showing improved performance even when applied to pretrained models.

To further enhance FL performance, several works have explored the integration of differential privacy \[[12](http://arxiv.org/abs/2209.05424)\] and secure aggregation \[[13](http://arxiv.org/abs/2006.12097)\] to ensure data confidentiality. These techniques are crucial for maintaining privacy in FL while ensuring model accuracy. Furthermore, the use of conformal predictions \[[14](http://arxiv.org/abs/2007.06081)\] has been proposed to improve the calibration and interpretability of federated models, addressing concerns related to poor calibration and lack of interpretability in clinical settings.

In summary, while existing FL methods have made significant strides in addressing data and model heterogeneity, there remains a need for more robust and adaptive approaches that can effectively handle the complexities of real-world FL scenarios. The proposed CHASe framework builds upon these prior works by introducing a novel method for client heterogeneity-aware data selection, which is critical for improving both the effectiveness and efficiency of federated active learning.

References:  
\[[1](http://arxiv.org/abs/2504.01921)\] http://arxiv.org/abs/2504.01921  
\[[2](http://arxiv.org/abs/2504.11216)\] http://arxiv.org/abs/2504.11216  
\[[3](http://arxiv.org/abs/2206.10032)\] http://arxiv.org/abs/2206.10032  
\[[4](http://arxiv.org/abs/2011.06393)\] http://arxiv.org/abs/2011.06393  
\[[5](http://arxiv.org/abs/2205.12493)\] http://arxiv.org/abs/2205.12493  
\[[6](http://arxiv.org/abs/2207.08187)\] http://arxiv.org/abs/2207.08187  
\[[7](http://arxiv.org/abs/2110.06978)\] http://arxiv.org/abs/2110.06978  
\[[8](http://arxiv.org/abs/2411.01240)\] http://arxiv.org/abs/2411.01240  
\[[9](http://arxiv.org/abs/2206.05507)\] http://arxiv.org/abs/2206.05507  
\[[10](http://arxiv.org/abs/2309.14675)\] http://arxiv.org/abs/2309.14675  
\[[11](http://arxiv.org/abs/2408.09545)\] http://arxiv.org/abs/2311.13267  
\[[12](http://arxiv.org/abs/2209.05424)\] http://arxiv.org/abs/2305.11236  
\[[13](http://arxiv.org/abs/2006.12097)\] http://arxiv.org/abs/2302.13473  
\[[14](http://arxiv.org/abs/2007.06081)\] http://arxiv.org/abs/2110.07661
