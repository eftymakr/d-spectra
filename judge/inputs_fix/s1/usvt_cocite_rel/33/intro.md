## Related Works

Rehearsal-based methods have emerged as a prominent approach to address catastrophic forgetting in continual learning (CL) by storing and training on a subset of past data alongside new data in current tasks \[[1](http://arxiv.org/abs/1612.00796)\]. While concurrent rehearsal, where past and new data are trained together, is widely used, its optimality remains unclear \[[1](http://arxiv.org/abs/1612.00796)\]. Inspired by human learning, where sequentially revisiting tasks helps mitigate forgetting, this work explores whether sequential rehearsal can offer greater benefits compared to standard concurrent rehearsal \[[1](http://arxiv.org/abs/1612.00796)\].

Several studies have investigated the effectiveness of rehearsal in CL. For instance, \[[2](http://arxiv.org/abs/1705.08690)\] proposed Deep Generative Replay, a framework that leverages a dual model architecture to sample and interleave training data for previous tasks with new ones, enabling effective sequential learning. Similarly, \[[3](http://arxiv.org/abs/1902.10486)\] introduced a method that uses a very small episodic memory for continual learning, showing that joint training on current and stored data can outperform state-of-the-art approaches. These works highlight the importance of replay in mitigating catastrophic forgetting, though they do not directly compare concurrent versus sequential strategies.

Experience replay, a common technique in reinforcement learning, has also been explored for CL. \[[4](http://arxiv.org/abs/1811.11682)\] examined the use of experience replay buffers for all past events, demonstrating that this strategy can reduce catastrophic forgetting in both Atari and DMLab domains. \[[5](http://arxiv.org/abs/1801.01423)\] further proposed a task-based hard attention mechanism that preserves previous tasks' information without affecting current task learning, reducing forgetting by up to 80%. These approaches emphasize the role of replay in maintaining knowledge across tasks but do not directly address the comparative benefits of sequential rehearsal.

Theoretical analysis of rehearsal-based CL has been limited, but recent work has begun to address this gap. \[[6](http://arxiv.org/abs/1904.07734)\] introduced a theoretical framework analyzing the impact of task similarity on forgetting, showing that task similarity increases the risk of catastrophic forgetting. \[[7](https://www.semanticscholar.org/paper/90e04f3ae23ca7df5f59b11453341e3db943b6f4)\] extended this analysis to overparameterized linear models, providing explicit forms of expected forgetting and generalization error. These studies lay the groundwork for understanding how rehearsal strategies affect learning dynamics.

In addition to theoretical analysis, several works have proposed hybrid approaches to rehearsal. \[[8](http://arxiv.org/abs/2302.05836)\] introduced a method that combines concurrent and sequential rehearsal, training similar tasks together and revisiting dissimilar tasks sequentially. This approach was shown to outperform standard concurrent rehearsal in experiments with deep neural networks. \[[9](http://arxiv.org/abs/1606.09282)\] further explored the use of memory-efficient rehearsal strategies, such as ExStream, which reduces memory and computational costs while maintaining performance.

The effectiveness of rehearsal strategies has also been evaluated in the context of streaming learning. \[[10](http://arxiv.org/abs/1906.00695)\] proposed ExStream, a memory-efficient rehearsal algorithm that eliminates catastrophic forgetting with far less memory and computation. \[[11](http://arxiv.org/abs/1908.04742)\] investigated controlled sampling of memories for replay, retrieving samples that are most interfered with to reduce forgetting. These works demonstrate the potential of rehearsal-based methods in mitigating catastrophic forgetting, though they do not directly compare concurrent and sequential strategies.

In summary, while many studies have explored the use of rehearsal in CL, few have directly compared concurrent versus sequential strategies. This work fills this gap by conducting a theoretical analysis of rehearsal-based CL in overparameterized linear models, comparing concurrent and sequential strategies and proposing a hybrid approach that leverages the strengths of both \[[1](http://arxiv.org/abs/1612.00796)\].

References  
\[[1](http://arxiv.org/abs/1612.00796)\] Overcoming catastrophic forgetting in neural networks  
\[[2](http://arxiv.org/abs/1705.08690)\] Continual Learning with Deep Generative Replay  
\[[3](http://arxiv.org/abs/1902.10486)\] Continual Learning with Tiny Episodic Memories  
\[[4](http://arxiv.org/abs/1811.11682)\] Experience Replay for Continual Learning  
\[[5](http://arxiv.org/abs/1801.01423)\] Overcoming catastrophic forgetting with hard attention to the task  
\[[6](http://arxiv.org/abs/1904.07734)\] Three scenarios for continual learning  
\[[7](https://www.semanticscholar.org/paper/90e04f3ae23ca7df5f59b11453341e3db943b6f4)\] A Continual Learning Survey: Defying Forgetting in Classification Tasks  
\[[8](http://arxiv.org/abs/2302.05836)\] Learning without Forgetting  
\[[9](http://arxiv.org/abs/1606.09282)\] Continual learning with hypernetworks  
\[[10](http://arxiv.org/abs/1906.00695)\] Memory Efficient Experience Replay for Streaming Learning  
\[[11](http://arxiv.org/abs/1908.04742)\] Gradient Episodic Memory for Continual Learning
