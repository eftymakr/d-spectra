## Related Works

The growing adoption of cloud-native applications has led to increased reliance on managed cloud services and containerization technologies such as Kubernetes \[[1](http://arxiv.org/abs/2501.14753)\]. These technologies enable rapid deployment and scalability, but they also introduce new challenges in cost management, particularly in the context of network usage and infrastructure expenses \[[2](http://arxiv.org/abs/1901.04946)\]. FinOps, an emerging discipline that combines financial management with cloud operations, has gained traction as a means to optimize costs in cloud-based applications \[[3](http://arxiv.org/abs/2104.02423)\]. While prior research has focused on system-level optimization strategies for resource efficiency in containerized systems \[[4](http://arxiv.org/abs/2307.12479)\], the analysis of network costs in Kubernetes clusters remains underexplored \[[5](http://arxiv.org/abs/2405.12311)\].

Several studies have investigated the use of Kubernetes for orchestrating microservices and managing containerized applications. For instance, Kubernetes has been evaluated as a platform for ensuring availability in microservice architectures, though its default configuration has been found to result in significant service outages in certain scenarios \[[6](http://arxiv.org/abs/2006.15275)\]. Additionally, the performance and availability of Kubernetes have been questioned in edge computing environments due to the limitations of its etcd-based state management \[[7](http://arxiv.org/abs/2207.01222)\]. To address these challenges, researchers have proposed modifications to Kubernetes, such as adopting an eventually consistent approach to improve scalability and performance \[[8](http://arxiv.org/abs/2401.07417)\].

In the context of cost optimization, the FinOps framework has been introduced as a solution for managing cloud spend through budgeting, enforcement of spending limits, and predictive cost estimation using Infrastructure-as-Code \[[9](http://arxiv.org/abs/2301.01178)\]. This aligns with broader efforts to reduce cloud costs, particularly in AI and machine learning workloads, where GPU compute represents a significant portion of technical budgets \[[10](http://arxiv.org/abs/1507.05492)\]. Techniques such as model quantization, GPU instance selection, and inference optimization have been explored to achieve substantial cost savings \[[11](http://arxiv.org/abs/2502.02842)\]. Furthermore, solutions like SpotKube have been developed to optimize microservices deployment costs using Kubernetes and spot pricing, ensuring cost-effectiveness without compromising performance \[[12](http://arxiv.org/abs/2412.15778)\].

The integration of workflow systems with Kubernetes has also been a focus of recent research. For example, KubeAdaptor has been proposed as a docking framework to ensure consistency in task scheduling order between workflow systems and Kubernetes, improving the efficiency of containerized workflows \[[13](http://arxiv.org/abs/1207.2799)\]. Additionally, efforts have been made to extend Kubernetes networking to support large-scale and distributed scenarios by leveraging Segment Routing over IPv6 (SRv6), offering enhanced traffic engineering capabilities \[[14](http://arxiv.org/abs/2105.01939)\].

In summary, the related works highlight the growing interest in optimizing cloud costs, particularly in Kubernetes-based environments, and the need for more sophisticated approaches to manage network and infrastructure expenses. These studies provide a foundation for further research into FinOps practices and network cost optimization in cloud-native systems. 

References:  
\[[1](http://arxiv.org/abs/2501.14753)\] http://arxiv.org/abs/2501.14753  
\[[2](http://arxiv.org/abs/1901.04946)\] http://arxiv.org/abs/1901.04946  
\[[3](http://arxiv.org/abs/2104.02423)\] http://arxiv.org/abs/2307.12479  
\[[4](http://arxiv.org/abs/2307.12479)\] http://arxiv.org/abs/2307.12479  
\[[5](http://arxiv.org/abs/2405.12311)\] http://arxiv.org/abs/2307.12479  
\[[6](http://arxiv.org/abs/2006.15275)\] http://arxiv.org/abs/1901.04946  
\[[7](http://arxiv.org/abs/2207.01222)\] http://arxiv.org/abs/2104.02423  
\[[8](http://arxiv.org/abs/2401.07417)\] http://arxiv.org/abs/2104.02423  
\[[9](http://arxiv.org/abs/2301.01178)\] http://arxiv.org/abs/2501.14753  
\[[10](http://arxiv.org/abs/1507.05492)\] http://arxiv.org/abs/2307.12479  
\[[11](http://arxiv.org/abs/2502.02842)\] http://arxiv.org/abs/2307.12479  
\[[12](http://arxiv.org/abs/2412.15778)\] http://arxiv.org/abs/2405.12311  
\[[13](http://arxiv.org/abs/1207.2799)\] http://arxiv.org/abs/2207.01222  
\[[14](http://arxiv.org/abs/2105.01939)\] http://arxiv.org/abs/2301.01178
