## Related Works

Federated learning (FL) has emerged as a promising paradigm for training machine learning models on distributed, private data without exposing raw data samples \[[1](http://arxiv.org/abs/1910.01991)\]. However, existing FL approaches often struggle with data heterogeneity across clients, leading to suboptimal model performance \[[2](http://arxiv.org/abs/1804.08333)\]. This challenge is further exacerbated in federated active learning (FAL), where the goal is to reduce annotation costs by selectively labeling the most informative samples while maintaining data privacy \[[3](http://arxiv.org/abs/1511.03575)\]. Despite recent advances, many FAL methods fail to account for the dynamic nature of client data distributions and the associated fluctuations in model parameters, which can significantly degrade accuracy \[[4](http://arxiv.org/abs/1909.12488)\].

Several works have explored the use of federated learning for heterogeneous data. For example, \[[5](http://arxiv.org/abs/2002.07948)\] introduces clustered federated learning (CFL), which groups clients based on their data distribution to improve model performance. This approach leverages geometric properties of the loss surface to form clusters and allows for more specialized models without requiring prior knowledge of the number of clusters. Similarly, \[[6](http://arxiv.org/abs/1802.07876)\] proposes a framework for federated multitask learning, which enables clients to train on their own data while sharing knowledge across tasks. These methods highlight the importance of addressing data heterogeneity in FL settings.

In the context of personalized federated learning, \[[7](http://arxiv.org/abs/2006.12097)\] and \[[8](http://arxiv.org/abs/2010.01264)\] explore approaches that allow each client to adapt the global model to their local data. \[[7](http://arxiv.org/abs/2006.12097)\] introduces a meta-learning-based approach to personalize models, while \[[8](http://arxiv.org/abs/2010.01264)\] proposes a method that enables users to fine-tune the global model with minimal additional computation. These works demonstrate that personalization can enhance model accuracy and adaptability, especially when data is non-i.i.d. across clients.

To improve the efficiency and fairness of federated learning, \[[9](http://arxiv.org/abs/2104.13417)\] and \[[10](http://arxiv.org/abs/1106.5730)\] propose methods that address communication bottlenecks and resource constraints. \[[9](http://arxiv.org/abs/2104.13417)\] introduces a framework for fair federated learning, which ensures a more uniform accuracy distribution across clients, while \[[10](http://arxiv.org/abs/1106.5730)\] focuses on optimizing client selection based on their resource capabilities. These approaches are crucial for ensuring that FL can scale effectively in real-world scenarios.

Additionally, \[[11](http://arxiv.org/abs/1610.02527)\] and \[[12](http://arxiv.org/abs/2206.05507)\] explore the use of data augmentation and synthetic data generation to mitigate the effects of non-IID data in FL. \[[11](http://arxiv.org/abs/1610.02527)\] proposes a method for generating synthetic data to improve the consistency of local models, while \[[12](http://arxiv.org/abs/2206.05507)\] introduces a framework that uses generative adversarial networks (GANs) to create synthetic data for clients with limited data. These techniques can help bridge the gap between client data distributions and improve the global model's generalization.

In summary, while existing FL and FAL methods have made significant strides, there remains a need for approaches that can effectively handle data heterogeneity, improve model personalization, and ensure fairness and efficiency in distributed learning settings. The proposed CHASe framework addresses these challenges by focusing on identifying high-epistemic variation samples and improving data selection efficiency through novel techniques \[[13](http://arxiv.org/abs/1705.10467)\].

1. \[[1](http://arxiv.org/abs/1910.01991)\] http://arxiv.org/abs/1910.01991  
2. \[[2](http://arxiv.org/abs/1804.08333)\] http://arxiv.org/abs/1804.08333  
3. \[[3](http://arxiv.org/abs/1511.03575)\] http://arxiv.org/abs/1511.03575  
4. \[[4](http://arxiv.org/abs/1909.12488)\] http://arxiv.org/abs/1909.12488  
5. \[[5](http://arxiv.org/abs/2002.07948)\] http://arxiv.org/abs/2006.12097  
6. \[[6](http://arxiv.org/abs/1802.07876)\] http://arxiv.org/abs/2010.01264  
7. \[[7](http://arxiv.org/abs/2006.12097)\] http://arxiv.org/abs/2002.07948  
8. \[[8](http://arxiv.org/abs/2010.01264)\] http://arxiv.org/abs/2105.00243  
9. \[[9](http://arxiv.org/abs/2104.13417)\] http://arxiv.org/abs/1905.10497  
10. \[[10](http://arxiv.org/abs/1106.5730)\] http://arxiv.org/abs/2010.01243  
11. \[[11](http://arxiv.org/abs/1610.02527)\] http://arxiv.org/abs/2206.05507  
12. \[[12](http://arxiv.org/abs/2206.05507)\] http://arxiv.org/abs/2104.13417  
13. \[[13](http://arxiv.org/abs/1705.10467)\] http://arxiv.org/abs/2210.04505
