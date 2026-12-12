## Related Works

Calibration of deep learning models has been extensively studied, with a focus on improving the alignment between predicted probabilities and actual correctness. Early work on neural network calibration highlighted the poor calibration of modern models compared to older architectures, attributing this to factors such as depth, width, and Batch Normalization \[[1](http://arxiv.org/abs/1706.04599)\]. This issue is particularly critical in safety-critical applications where reliable uncertainty estimates are essential \[[10](http://arxiv.org/abs/1906.02530)\]. 

Several approaches have been proposed to address this challenge. Temperature scaling, a simple post-hoc calibration method, has been shown to effectively improve calibration across various architectures and datasets \[[1](http://arxiv.org/abs/1706.04599)\]. More recently, focal loss has been introduced as a training objective that inherently promotes better calibration while maintaining high accuracy \[[2](http://arxiv.org/abs/2002.09437)\]. This method, when combined with temperature scaling, achieves state-of-the-art results without compromising performance \[[2](http://arxiv.org/abs/2002.09437)\]. 

The need for flexible and expressive calibration methods has also been emphasized. Traditional calibration techniques often rely on fixed forms, such as piece-wise linear functions, which limit their ability to model complex calibration landscapes \[[24](http://arxiv.org/abs/1911.00104)\]. To overcome this, researchers have explored deep ensemble methods, which provide high-quality predictive uncertainty estimates by leveraging multiple models \[[3](http://arxiv.org/abs/1612.01474)\]. These methods are particularly effective in capturing uncertainty in out-of-distribution scenarios \[[3](http://arxiv.org/abs/1612.01474)\]. 

Another line of work focuses on improving calibration through training objectives that directly incorporate calibration constraints. For example, the Soft Calibration Objectives for Neural Networks \[[12](http://arxiv.org/abs/2108.00106)\] propose differentiable losses based on a continuous version of binning, which achieve state-of-the-art results with minimal accuracy loss. Similarly, the work on Mixup training \[[13](http://arxiv.org/abs/1905.11001)\] shows that training with label smoothing and feature mixing leads to better-calibrated models, particularly in out-of-distribution settings. 

The importance of monotonicity in calibration has also been explored. The Unconstrained Monotonic Neural Network (UMNN) \[[9](http://arxiv.org/abs/1908.05164)\] is designed to learn arbitrary monotonic functions, offering greater flexibility compared to traditional calibration methods. This approach ensures that the calibration function preserves the relative order of predictions while avoiding excessive distortion. 

Recent studies have also investigated the effectiveness of post-hoc calibration methods in large-scale settings. For example, the work on Deep Ensembles \[[3](http://arxiv.org/abs/1612.01474)\] demonstrates that ensembles of models can produce well-calibrated uncertainty estimates, which are as good or better than Bayesian methods \[[3](http://arxiv.org/abs/1612.01474)\]. Additionally, the paper on Consistency Calibration \[[25](http://arxiv.org/abs/2410.12295)\] introduces a post-hoc method that leverages the consistency of predictions across perturbed inputs to improve calibration, particularly in scenarios where additional data is not available. 

In summary, while many approaches have been proposed to improve model calibration, the need for flexible, expressive, and effective calibration methods remains a key challenge. The proposed method, which utilizes an Unconstrained Monotonic Neural Network and a novel loss function, addresses these limitations by offering greater modeling power and flexibility while maintaining the integrity of the original predictions \[[24](http://arxiv.org/abs/1911.00104)\].

1. On Calibration of Modern Neural Networks \[[1](http://arxiv.org/abs/1706.04599)\]  
2. Calibrating Deep Neural Networks using Focal Loss \[[2](http://arxiv.org/abs/2002.09437)\]  
3. Simple and Scalable Predictive Uncertainty Estimation using Deep Ensembles \[[3](http://arxiv.org/abs/1612.01474)\]  
4. Improving model calibration with accuracy versus uncertainty optimization \[[4](http://arxiv.org/abs/2012.07923)\]  
5. Revisiting the Calibration of Modern Neural Networks \[[5](http://arxiv.org/abs/2106.07998)\]  
6. Measuring Calibration in Deep Learning \[[6](http://arxiv.org/abs/1904.01685)\]  
7. Accurate Uncertainties for Deep Learning Using Calibrated Regression \[[7](http://arxiv.org/abs/1807.00263)\]  
8. Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift \[[8](http://arxiv.org/abs/1502.03167)\]  
9. Unconstrained Monotonic Neural Networks \[[9](http://arxiv.org/abs/1908.05164)\]  
10. Can You Trust Your Model's Uncertainty? Evaluating Predictive Uncertainty Under Dataset Shift \[[10](http://arxiv.org/abs/1906.02530)\]  
11. Deep Residual Learning for Image Recognition \[[11](http://arxiv.org/abs/1512.03385)\]  
12. Soft Calibration Objectives for Neural Networks \[[12](http://arxiv.org/abs/2108.00106)\]  
13. On Mixup Training: Improved Calibration and Predictive Uncertainty for Deep Neural Networks \[[13](http://arxiv.org/abs/1905.11001)\]  
14. Calibration of Neural Networks using Splines \[[14](http://arxiv.org/abs/2006.12800)\]  
15. Improving neural networks by preventing co-adaptation of feature detectors \[[15](http://arxiv.org/abs/1207.0580)\]  
16. Mix-n-Match: Ensemble and Compositional Methods for Uncertainty Calibration in Deep Learning \[[16](http://arxiv.org/abs/2003.07329)\]  
17. Intriguing properties of neural networks \[[17](http://arxiv.org/abs/1312.6199)\]  
18. A Simple Framework for Contrastive Learning of Visual Representations \[[18](http://arxiv.org/abs/2002.05709)\]  
19. Dropout as a Bayesian Approximation: Representing Model Uncertainty in Deep Learning \[[19](http://arxiv.org/abs/1506.02142)\]  
20. Scale Calibration of Deep Ranking Models \[[20](https://www.semanticscholar.org/paper/7f6bb146b9c1504ec77100e640d624bdc204f0ac)\]  
21. Intra Order-preserving Functions for Calibration of Multi-Class Neural Networks \[[21](http://arxiv.org/abs/2003.06820)\]  
22. When Does Optimizing a Proper Loss Yield Calibration? \[[22](http://arxiv.org/abs/2305.18764)\]  
23. Explaining and Harnessing Adversarial Examples \[[23](http://arxiv.org/abs/1412.6572)\]  
24. Towards calibrated and scalable uncertainty representations for neural networks \[[24](http://arxiv.org/abs/1911.00104)\]  
25. Consistency Calibration: Improving Uncertainty Calibration via Consistency among Perturbed Neighbors \[[25](http://arxiv.org/abs/2410.12295)\]
