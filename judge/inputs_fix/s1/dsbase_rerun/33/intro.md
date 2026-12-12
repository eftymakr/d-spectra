## Related Works

Rehearsal-based methods have been widely studied in continual learning (CL) to mitigate catastrophic forgetting by storing and reusing a subset of past data during training \[[1' 2022-03-28](http://arxiv.org/abs/2203.14544v1)\]. These methods are particularly effective in scenarios where the model must learn from a non-stationary data stream while preserving previously acquired knowledge \[[2' 2020-04-22](http://arxiv.org/abs/2004.10862v1)\]. A common approach is concurrent rehearsal, where past and new data are trained together \[[3' 2021-04-15](http://arxiv.org/abs/2104.07446v1)\]. However, recent work has questioned whether this strategy is always optimal, especially in cases where tasks are dissimilar \[[4' 2018-10-24](http://arxiv.org/abs/1810.10612v1)\]. Inspired by human learning, where revisiting tasks sequentially helps reduce forgetting, there is growing interest in sequential rehearsal, where new data is trained first, followed by revisiting past data \[[5' 2018-10-30](http://arxiv.org/abs/1810.12488v4)\]. This approach has shown potential in improving generalization and reducing forgetting in certain settings \[[6' 2021-09-13](http://arxiv.org/abs/2109.06099v3)\].

Several studies have explored the effectiveness of rehearsal strategies in different CL scenarios. For example, \[[7' 2023-08-20](http://arxiv.org/abs/2308.10328v3)\] highlights the limitations of rehearsal, noting that models trained sequentially with rehearsal may overfit to the stored samples, leading to poor generalization. This suggests that while rehearsal can be beneficial, it is not without its challenges. In contrast, \[[8' 2023-08-25](http://arxiv.org/abs/2308.13646v2)\] proposes a gradient-matching coreset selection method that allows for efficient rehearsal without requiring full model training, which could be particularly useful in resource-constrained settings. The work in \[[9' 2023-03-06](http://arxiv.org/abs/2303.02954v1)\] further explores the issue of domain drift in rehearsal-based methods, proposing a centroid distance distillation approach to reduce the risk of forgetting by aligning representations across tasks.

In addition to rehearsal, other strategies have been proposed to address catastrophic forgetting. These include regularization-based methods, such as elastic weight consolidation, which attempt to preserve important parameters for previously learned tasks \[[10' 2025-04-14](http://arxiv.org/abs/2504.10561v2)\]. However, \[[11' 2018-11-29](http://arxiv.org/abs/1811.12273v1)\] demonstrates that such methods often fail in scenarios where task identity must be inferred, suggesting that replay-based approaches may be more effective. This aligns with findings from \[[12' 2019-04-15](http://arxiv.org/abs/1904.07734v1)\], which show that replaying representations of previous experiences is essential for solving class-incremental learning tasks. Furthermore, \[[13' 2023-12-01](http://arxiv.org/abs/2312.00276v3)\] introduces a metalearning approach that trains neural networks to metalearn their own continual learning algorithms, offering a promising direction for automated continual learning.

Recent work has also explored the use of generative models in rehearsal-based methods. For instance, \[[14' 2019-05-28](http://arxiv.org/abs/1905.12019v5)\] proposes a probabilistic approach that combines generative replay with open set recognition, enabling models to distinguish between known and unknown tasks while retaining previously learned knowledge. This is particularly relevant in scenarios where the data distribution changes over time \[[15' 2022-06-16](http://arxiv.org/abs/2206.07932v1)\]. Additionally, \[[16' 2024-10-25](http://arxiv.org/abs/2410.19925v2)\] investigates the use of continual learning to improve multimodal large language models, demonstrating that careful selection of rehearsal strategies can enhance visual understanding without significant loss in linguistic performance.

In summary, while concurrent rehearsal remains a popular approach, recent studies suggest that sequential rehearsal and hybrid strategies may offer superior performance in certain scenarios. These findings are supported by both theoretical analysis and empirical evaluation across a range of CL settings \[[17' 2019-05-29](http://arxiv.org/abs/1905.12588v2)\].

### References

1. \[[1' 2022-03-28](http://arxiv.org/abs/2203.14544v1)\] http://arxiv.org/abs/2203.14544v1  
2. \[[2' 2020-04-22](http://arxiv.org/abs/2004.10862v1)\] http://arxiv.org/abs/2004.10862v1  
3. \[[3' 2021-04-15](http://arxiv.org/abs/2104.07446v1)\] http://arxiv.org/abs/2104.07446v1  
4. \[[4' 2018-10-24](http://arxiv.org/abs/1810.10612v1)\] http://arxiv.org/abs/1810.10612v1  
5. \[[5' 2018-10-30](http://arxiv.org/abs/1810.12488v4)\] http://arxiv.org/abs/1810.12488v4  
6. \[[6' 2021-09-13](http://arxiv.org/abs/2109.06099v3)\] http://arxiv.org/abs/2308.10328v3  
7. \[[7' 2023-08-20](http://arxiv.org/abs/2308.10328v3)\] http://arxiv.org/abs/2308.13646v2  
8. \[[8' 2023-08-25](http://arxiv.org/abs/2308.13646v2)\] http://arxiv.org/abs/2303.02954v1  
9. \[[9' 2023-03-06](http://arxiv.org/abs/2303.02954v1)\] http://arxiv.org/abs/2504.10561v2  
10. \[[10' 2025-04-14](http://arxiv.org/abs/2504.10561v2)\] http://arxiv.org/abs/1811.12273v1  
11. \[[11' 2018-11-29](http://arxiv.org/abs/1811.12273v1)\] http://arxiv.org/abs/1904.07734v1  
12. \[[12' 2019-04-15](http://arxiv.org/abs/1904.07734v1)\] http://arxiv.org/abs/2312.00276v3  
13. \[[13' 2023-12-01](http://arxiv.org/abs/2312.00276v3)\] http://arxiv.org/abs/1905.12019v5  
14. \[[14' 2019-05-28](http://arxiv.org/abs/1905.12019v5)\] http://arxiv.org/abs/2206.07932v1  
15. \[[15' 2022-06-16](http://arxiv.org/abs/2206.07932v1)\] http://arxiv.org/abs/2410.19925v2  
16. \[[16' 2024-10-25](http://arxiv.org/abs/2410.19925v2)\] http://arxiv.org/abs/1905.12588v2  
17. \[[17' 2019-05-29](http://arxiv.org/abs/1905.12588v2)\] http://arxiv.org/abs/2011.12216v3
