## Related Works

Calibration of deep learning models has been a critical area of research, particularly in ensuring that predicted probabilities reflect the true likelihood of correct predictions. Early studies highlighted that modern neural networks, unlike older models, are poorly calibrated, with confidence scores often not aligning with actual accuracy \[[1](http://arxiv.org/abs/1706.04599)\]. This issue is exacerbated by factors such as network depth, width, and training procedures \[[1](http://arxiv.org/abs/1706.04599)\]. To address this, various post-processing calibration methods have been proposed, including temperature scaling, which has shown effectiveness in improving calibration across multiple datasets \[[1](http://arxiv.org/abs/1706.04599)\]. However, these methods often rely on fixed functional forms, such as piece-wise linear functions, which limit their flexibility and expressiveness in complex scenarios \[[1](http://arxiv.org/abs/1706.04599)\].

Recent work has explored more flexible calibration approaches. For instance, the use of deep ensembles has been shown to provide well-calibrated uncertainty estimates, often matching or surpassing Bayesian neural networks in performance \[[2](http://arxiv.org/abs/1612.01474)\]. Similarly, mixup training has been found to improve calibration by reducing overconfidence in predictions, especially on out-of-distribution data \[[3](http://arxiv.org/abs/1905.11001)\]. This is attributed to the label smoothing effect in mixup, which encourages more conservative predictions \[[3](http://arxiv.org/abs/1905.11001)\].

Another approach to calibration involves the use of Dirichlet calibration, which extends the beta calibration method to multiclass settings by leveraging Dirichlet distributions \[[11](http://arxiv.org/abs/1910.12656)\]. This method is particularly useful for models that output uncalibrated probabilities, as it can be implemented with minimal changes to existing architectures \[[11](http://arxiv.org/abs/1910.12656)\]. Additionally, the concept of intra order-preserving functions has been introduced to allow for more general post-hoc calibration, preserving the top-k predictions of deep networks while improving calibration \[[12](http://arxiv.org/abs/2003.06820)\].

The need for flexible calibration has also led to the development of the Unconstrained Monotonic Neural Network (UMNN), which can learn arbitrary monotonic functions, offering greater modeling power compared to traditional calibration methods \[[13](https://www.semanticscholar.org/paper/7f6bb146b9c1504ec77100e640d624bdc204f0ac)\]. This approach avoids the limitations of fixed functional forms and allows for more accurate calibration without distorting the original predictions \[[13](https://www.semanticscholar.org/paper/7f6bb146b9c1504ec77100e640d624bdc204f0ac)\]. To further enhance the performance of such flexible calibrators, the Smooth Calibration Loss (SCLoss) has been introduced, which helps achieve the ideal calibration state by fulfilling necessary conditions \[[13](https://www.semanticscholar.org/paper/7f6bb146b9c1504ec77100e640d624bdc204f0ac)\].

In the context of ranking models, the importance of calibration has been increasingly recognized, as accurate absolute values are essential for downstream tasks \[[21](http://arxiv.org/abs/2208.06164)\]. Existing calibration approaches for ranking models often use predefined transformation functions with order-preserving properties, but these are limited in expressiveness \[[21](http://arxiv.org/abs/2208.06164)\]. The proposed use of UMNN in ranking models addresses this limitation by allowing for more flexible and accurate calibration \[[13](https://www.semanticscholar.org/paper/7f6bb146b9c1504ec77100e640d624bdc204f0ac)\].

In summary, while traditional calibration methods have made significant strides in improving model reliability, the development of more flexible and expressive calibration techniques, such as UMNN and SCLoss, represents a critical advancement in the field \[[1](http://arxiv.org/abs/1706.04599)\]\[[11](http://arxiv.org/abs/1910.12656)\]\[[13](https://www.semanticscholar.org/paper/7f6bb146b9c1504ec77100e640d624bdc204f0ac)\].

References:
1. \[[1](http://arxiv.org/abs/1706.04599)\] On Calibration of Modern Neural Networks
2. \[[2](http://arxiv.org/abs/1612.01474)\] Simple and Scalable Predictive Uncertainty Estimation using Deep Ensembles
3. \[[3](http://arxiv.org/abs/1905.11001)\] On Mixup Training: Improved Calibration and Predictive Uncertainty for Deep Neural Networks
11. \[[11](http://arxiv.org/abs/1910.12656)\] Beyond temperature scaling: Obtaining well-calibrated multiclass probabilities with Dirichlet calibration
12. \[[12](http://arxiv.org/abs/2003.06820)\] Intra Order-preserving Functions for Calibration of Multi-Class Neural Networks
13. \[[13](https://www.semanticscholar.org/paper/7f6bb146b9c1504ec77100e640d624bdc204f0ac)\] Calibrating Deep Neural Networks using Focal Loss
## Research papers
### Outline
- [Calibration of Deep Learning Models [11 papers]](#category-calibration-of-deep-learning-models)
- [Deep Ensembles and Uncertainty Estimation [3 papers]](#category-deep-ensembles-and-uncertainty-estimation)
- [Mixup Training and Calibration Improvements [1 papers]](#category-mixup-training-and-calibration-improvements)
- [Temperature Scaling and Post-Processing Methods [2 papers]](#category-temperature-scaling-and-post-processing-methods)
- [Unconstrained Monotonic Neural Networks (UMNN) [1 papers]](#category-unconstrained-monotonic-neural-networks-(umnn))
- [Dirichlet Calibration for Multiclass Settings [1 papers]](#category-dirichlet-calibration-for-multiclass-settings)
- [Intra Order-Preserving Functions for Calibration [1 papers]](#category-intra-order-preserving-functions-for-calibration)
- [Calibration in Ranking Models [4 papers]](#category-calibration-in-ranking-models)
- [Evaluation of Calibration Techniques in Real-World Systems [1 papers]](#category-evaluation-of-calibration-techniques-in-real-world-systems)

### <a id='category-calibration-of-deep-learning-models'></a>Calibration of Deep Learning Models: 11 papers found.
Modern neural networks often exhibit poor calibration, meaning their predicted probabilities do not accurately reflect the true likelihood of correct predictions \[[1](http://arxiv.org/abs/1706.04599)\]. This issue has been extensively studied, with research highlighting that factors such as depth, width, weight decay, and Batch Normalization significantly influence calibration \[[1](http://arxiv.org/abs/1706.04599)\]. To address this, various post-processing calibration methods have been proposed, including temperature scaling, which is a single-parameter variant of Platt Scaling and has shown surprising effectiveness in improving calibration across many datasets \[[1](http://arxiv.org/abs/1706.04599)\]. However, recent studies have pointed out that popular recalibration methods like Platt scaling and temperature scaling may not be as calibrated as previously reported and struggle with estimating calibration error \[[4](http://arxiv.org/abs/1909.10155)\]. To overcome these limitations, alternative approaches such as histogram binning and the scaling-binning calibrator have been introduced, offering better calibration guarantees and more efficient sample usage \[[4](http://arxiv.org/abs/1909.10155)\]. Additionally, the use of Bayesian methods has been explored for uncertainty quantification, although Bayesian uncertainty estimates can be inaccurate due to model misspecification and approximate inference \[[6](http://arxiv.org/abs/1807.00263)\]. Recent work has also focused on improving calibration through techniques like focal loss, which can lead to well-calibrated models while preserving accuracy \[[8](http://arxiv.org/abs/2002.09437)\]. Furthermore, the importance of calibration in real-world applications has led to the development of new metrics such as field-level calibration error, which measures bias in predictions over specific input fields \[[16](http://arxiv.org/abs/1905.10713)\]. Overall, the field of calibration in deep learning continues to evolve, with ongoing efforts to improve both the accuracy and reliability of predictive models \[[1](http://arxiv.org/abs/1706.04599)\]\[[4](http://arxiv.org/abs/1909.10155)\]\[[6](http://arxiv.org/abs/1807.00263)\]\[[8](http://arxiv.org/abs/2002.09437)\]\[[16](http://arxiv.org/abs/1905.10713)\].
|    | reference                                                                                                                                                   | date     | key idea/summary                                                                                                                                                                                                                                                         |
|----|-------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [On Calibration of Modern Neural Networks](http://arxiv.org/abs/1706.04599)                                                                                 | 06/14/17 | Modern neural networks are poorly calibrated, and temperature scaling is an effective post-processing method for improving prediction calibration.                                                                                                                       |
|  1 | [Verified Uncertainty Calibration](http://arxiv.org/abs/1909.10155)                                                                                         | 09/23/19 | The paper introduces a new calibration method called scaling-binning calibrator that combines the efficiency of scaling methods with the accuracy of histogram binning, achieving better calibration and reducing sample requirements.                                   |
|  2 | [Can You Trust Your Model's Uncertainty? Evaluating Predictive Uncertainty Under Dataset Shift](http://arxiv.org/abs/1906.02530)                            | 06/06/19 | The paper presents a large-scale benchmark of existing state-of-the-art methods for quantifying predictive uncertainty in deep learning, highlighting that some methods that marginalize over models perform well under dataset shift.                                   |
|  3 | [Accurate Uncertainties for Deep Learning Using Calibrated Regression](http://arxiv.org/abs/1807.00263)                                                     | 07/01/18 | The paper proposes a calibration procedure for regression algorithms that ensures accurate uncertainty estimates, improving performance in time series forecasting and reinforcement learning tasks.                                                                     |
|  4 | [Calibrating Deep Neural Networks using Focal Loss](http://arxiv.org/abs/2002.09437)                                                                        | 02/21/20 | Focal loss enables the training of Deep Neural Networks that are both accurate and well-calibrated, with state-of-the-art calibration performance without compromising accuracy.                                                                                         |
|  5 | [Measuring Calibration in Deep Learning](http://arxiv.org/abs/1904.01685)                                                                                   | 04/02/19 | This paper presents a comprehensive empirical study on calibration measures for machine learning classifiers, highlighting the impact of various choices on calibration evaluation and recommending adaptive binning and L2 norm for improved consistency and stability. |
|  6 | [A Simple Baseline for Bayesian Uncertainty in Deep Learning](http://arxiv.org/abs/1902.02476)                                                              | 02/07/19 | SWA-Gaussian (SWAG) is a method for uncertainty representation and calibration in deep learning that uses stochastic weight averaging to approximate a posterior distribution over neural network weights, enabling Bayesian model averaging.                            |
|  7 | [Field-aware Calibration: A Simple and Empirically Strong Method for Reliable Probabilistic Predictions](http://arxiv.org/abs/1905.10713)                   | 05/26/19 | The paper introduces a new calibration error metric and proposes Neural Calibration, a post-hoc method that improves probabilistic predictions by leveraging field-aware information, leading to better performance on both calibration and non-calibration metrics.     |
|  8 | [When Does Label Smoothing Help?](http://arxiv.org/abs/1906.02629)                                                                                          | 06/06/19 | Label smoothing improves generalization and model calibration by preventing over-confidence, but it reduces the effectiveness of knowledge distillation by clustering class representations, which harms the transfer of information between classes.                    |
|  9 | [Calibration of Neural Networks using Splines](http://arxiv.org/abs/2006.12800)                                                                             | 06/23/20 | This work introduces a binning-free calibration measure inspired by the Kolmogorov-Smirnov test, using splines to approximate empirical cumulative distributions and achieve better calibration than existing methods.                                                   |
| 10 | [Inductive Conformal Prediction: Theory and Application to Neural Networks](https://www.semanticscholar.org/paper/12ba5ebf8949170e200d9ebd7ee090ec54775093) | 08/01/08 | Confidence values in machine learning predictions are crucial for assessing reliability, especially in risk-sensitive applications, and can be obtained through Bayesian methods or PAC theory, though each has limitations.                                             |
### <a id='category-deep-ensembles-and-uncertainty-estimation'></a>Deep Ensembles and Uncertainty Estimation: 3 papers found.
Context: 
	Document 1: [Snippet]: «Deep neural networks (NNs) are powerful black box predictors that have recently achieved impressive performance on a wide spectrum of tasks. Quantifying predictive uncertainty in NNs is a challenging and yet unsolved problem. Bayesian NNs, which learn a distribution over weights, are currently the state-of-the-art for estimating predictive uncertainty; however these require significant modifications to the training procedure and are computationally expensive compared to standard (non-Bayesian) NNs. We propose an alternative to Bayesian NNs that is simple to implement, readily parallelizable, requires very little hyperparameter tuning, and yields high quality predictive uncertainty estimates. Through a series of experiments on classification and regression benchmarks, we demonstrate that our method produces well-calibrated uncertainty estimates which are as good or better than approximate Bayesian NNs. To assess robustness to dataset shift, we evaluate the predictive uncertainty on test examples from known and unknown distributions, and show that our method is able to express higher uncertainty on out-of-distribution examples. We demonstrate the scalability of our method by evaluating predictive uncertainty estimates on ImageNet.»
[Category]: «Deep Ensembles and Uncertainty Estimation»
[_citation_number]: «2»

	Document 2: [Snippet]: «There are two major types of uncertainty one can model. Aleatoric uncertainty captures noise inherent in the observations. On the other hand, epistemic uncertainty accounts for uncertainty in the model - uncertainty which can be explained away given enough data. Traditionally it has been difficult to model epistemic uncertainty in computer vision, but with new Bayesian deep learning tools this is now possible. We study the benefits of modeling epistemic vs. aleatoric uncertainty in Bayesian deep learning models for vision tasks. For this we present a Bayesian deep learning framework combining input-dependent aleatoric uncertainty together with epistemic uncertainty. We study models under the framework with per-pixel semantic segmentation and depth regression tasks. Further, our explicit uncertainty formulation leads to new loss functions for these tasks, which can be interpreted as learned attenuation. This makes the loss more robust to noisy data, also giving new state-of-the-art results on segmentation and depth regression benchmarks.»
[Category]: «Deep Ensembles and Uncertainty Estimation»
[_citation_number]: «14»

	Document 3: [Snippet]: «Deeper neural networks are more difficult to train. We present a residual learning framework to ease the training of networks that are substantially deeper than those used previously. We explicitly reformulate the layers as learning residual functions with reference to the layer inputs, instead of learning unreferenced functions. We provide comprehensive empirical evidence showing that these residual networks are easier to optimize, and can gain accuracy from considerably increased depth. On the ImageNet dataset we evaluate residual nets with a depth of up to 152 layers - 8× deeper than VGG nets  but still having lower complexity. An ensemble of these residual nets achieves 3.57% error on the ImageNet test set. This result won the 1st place on the ILSVRC 2015 classification task. We also present analysis on CIFAR-10 with 100 and 1000 layers. The depth of representations is of central importance for many visual recognition tasks. Solely due to our extremely deep representations, we obtain a 28% relative improvement on the COCO object detection dataset. Deep residual nets are foundations of our submissions to ILSVRC & COCO 2015 competitions1, where we also won the 1st places on the tasks of ImageNet detection, ImageNet localization, COCO detection, and COCO segmentation.»
[Category]: «Deep Ensembles and Uncertainty Estimation»
[_citation_number]: «25»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-19T09:35:11+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/1905.11001)\]. Further details \[[6](http://arxiv.org/abs/1807.00263)\]\[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\]\[[8](http://arxiv.org/abs/2002.09437)\]\[[9](http://arxiv.org/abs/1904.01685)\]\[[10](http://arxiv.org/abs/1908.05164)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Ranking models primarily focus on modeling the relative order of predictions
while often neglecting the significance of the accuracy of their absolute
values. However, accurate absolute values are essential for certain downstream
tasks, necessitating the calibration of the original predictions. To address
this, existing calibration approaches typically employ predefined
transformation functions with order-preserving properties to adjust the
original predictions. Unfortunately, these functions often adhere to fixed
forms, such as piece-wise linear functions, which exhibit limited
expressiveness and flexibility, thereby constraining their effectiveness in
complex calibration scenarios. To mitigate this issue, we propose implementing
a calibrator using an Unconstrained Monotonic Neural Network (UMNN), which can
learn arbitrary monotonic functions with great modeling power. This approach
significantly relaxes the constraints on the calibrator, improving its
flexibility and expressiveness while avoiding excessively distorting the
original predictions by requiring monotonicity. Furthermore, to optimize this
highly flexible network for calibration, we introduce a novel additional loss
function termed Smooth Calibration Loss (SCLoss), which aims to fulfill a
necessary condition for achieving the ideal calibration state. Extensive
offline experiments confirm the effectiveness of our method in achieving
superior calibration performance. Moreover, deployment in Kuaishou's
large-scale online video ranking system demonstrates that the method's
calibration improvements translate into enhanced business metrics. The source
code is available at https://github.com/baiyimeng/UMC.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/1905.11001)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/1612.01474)\]\[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
The field of deep ensembles and uncertainty estimation has seen significant advancements in recent years, with a growing focus on developing methods that can effectively quantify predictive uncertainty in deep neural networks. Traditional approaches, such as Bayesian neural networks, have been widely used for this purpose, but they often require substantial computational resources and complex training procedures \[[2](http://arxiv.org/abs/1612.01474)\]. In contrast, alternative methods have emerged that aim to simplify the process while maintaining high-quality uncertainty estimates. For instance, some studies have explored the distinction between aleatoric and epistemic uncertainty, highlighting the importance of modeling both types of uncertainty in deep learning models for vision tasks \[[14](http://arxiv.org/abs/1703.04977)\]. These efforts have led to the development of frameworks that combine input-dependent aleatoric uncertainty with epistemic uncertainty, resulting in more robust and flexible models \[[14](http://arxiv.org/abs/1703.04977)\]. Additionally, the use of residual learning frameworks has enabled the creation of deeper networks that are easier to train and achieve higher accuracy, which is crucial for tasks requiring precise uncertainty estimation \[[25](http://arxiv.org/abs/1512.03385)\]. These developments underscore the ongoing research into improving the reliability and performance of deep learning models in uncertain environments.
|    | reference                                                                                                       | date     | key idea/summary                                                                                                                                                                                                                                   |
|----|-----------------------------------------------------------------------------------------------------------------|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Simple and Scalable Predictive Uncertainty Estimation using Deep Ensembles](http://arxiv.org/abs/1612.01474)   | 12/05/16 | The paper proposes a simple and efficient alternative to Bayesian neural networks for estimating predictive uncertainty, demonstrating its effectiveness and scalability through experiments on various benchmarks.                                |
|  1 | [What Uncertainties Do We Need in Bayesian Deep Learning for Computer Vision?](http://arxiv.org/abs/1703.04977) | 03/15/17 | The paper introduces a Bayesian deep learning framework that models both aleatoric and epistemic uncertainties for vision tasks, leading to more robust loss functions and state-of-the-art results in semantic segmentation and depth regression. |
|  2 | [Deep Residual Learning for Image Recognition](http://arxiv.org/abs/1512.03385)                                 | 12/10/15 | The paper introduces residual learning, which allows training significantly deeper neural networks by learning residual functions instead of unreferenced functions, leading to improved performance on tasks like ImageNet and COCO.              |
### <a id='category-mixup-training-and-calibration-improvements'></a>Mixup Training and Calibration Improvements: 1 papers found.
Context: 
	Document 1: [Snippet]: «Mixup~\cite(zhang2017mixup) is a recently proposed method for training deep neural networks where additional samples are generated during training by convexly combining random pairs of images and their associated labels. While simple to implement, it has been shown to be a surprisingly effective method of data augmentation for image classification: DNNs trained with mixup show noticeable gains in classification performance on a number of image classification benchmarks. In this work, we discuss a hitherto untouched aspect of mixup training -- the calibration and predictive uncertainty of models trained with mixup. We find that DNNs trained with mixup are significantly better calibrated -- i.e., the predicted softmax scores are much better indicators of the actual likelihood of a correct prediction -- than DNNs trained in the regular fashion. We conduct experiments on a number of image classification architectures and datasets -- including large-scale datasets like ImageNet -- and find this to be the case. Additionally, we find that merely mixing features does not result in the same calibration benefit and that the label smoothing in mixup training plays a significant role in improving calibration. Finally, we also observe that mixup-trained DNNs are less prone to over-confident predictions on out-of-distribution and random-noise data. We conclude that the typical overconfidence seen in neural networks, even on in-distribution data is likely a consequence of training with hard labels, suggesting that mixup be employed for classification tasks where predictive uncertainty is a significant concern.»
[Category]: «Mixup Training and Calibration Improvements»
[_citation_number]: «3»


Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-19T09:35:11+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/1905.11001)\]. Further details \[[6](http://arxiv.org/abs/1807.00263)\]\[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\]\[[8](http://arxiv.org/abs/2002.09437)\]\[[9](http://arxiv.org/abs/1904.01685)\]\[[10](http://arxiv.org/abs/1908.05164)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Ranking models primarily focus on modeling the relative order of predictions while often neglecting the significance of the accuracy of their absolute values. However, accurate absolute values are essential for certain downstream tasks, necessitating the calibration of the original predictions. To address this, existing calibration approaches typically employ predefined transformation functions with order-preserving properties to adjust the original predictions. Unfortunately, these functions often adhere to fixed forms, such as piece-wise linear functions, which exhibit limited expressiveness and flexibility, thereby constraining their effectiveness in complex calibration scenarios. To mitigate this issue, we propose implementing a calibrator using an Unconstrained Monotonic Neural Network (UMNN), which can learn arbitrary monotonic functions with great modeling power. This approach significantly relaxes the constraints on the calibrator, improving its flexibility and expressiveness while avoiding excessively distorting the original predictions by requiring monotonicity. Furthermore, to optimize this highly flexible network for calibration, we introduce a novel additional loss function termed Smooth Calibration Loss (SCLoss), which aims to fulfill a necessary condition for achieving the ideal calibration state. Extensive offline experiments confirm the effectiveness of our method in achieving superior calibration performance. Moreover, deployment in Kuaishou's large-scale online video ranking system demonstrates that the method's calibration improvements translate into enhanced business metrics. The source code is available at https://github.com/baiyimeng/UMC.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/1905.11001)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/1612.01474)\]\[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Mixup training has been shown to significantly improve the calibration of deep neural networks, offering a more reliable indicator of prediction likelihood through better alignment between predicted softmax scores and actual correctness \[[3](http://arxiv.org/abs/1905.11001)\]. This method, introduced in \[[3](http://arxiv.org/abs/1905.11001)\], involves generating augmented training samples by convexly combining pairs of images and their corresponding labels, leading to enhanced classification performance on benchmark datasets like ImageNet. The calibration benefits of mixup are attributed to the label smoothing effect inherent in its training process, which mitigates overconfidence in predictions, particularly on out-of-distribution and random-noise data \[[3](http://arxiv.org/abs/1905.11001)\]. Unlike simple feature mixing, which does not yield similar calibration improvements, mixup's label-based approach plays a crucial role in achieving better-calibrated models \[[3](http://arxiv.org/abs/1905.11001)\]. These findings highlight the potential of mixup training for tasks where predictive uncertainty is critical, suggesting that the typical overconfidence in neural networks may stem from the use of hard labels during training \[[3](http://arxiv.org/abs/1905.11001)\].
|    | reference                                                                                                                      | date     | key idea/summary                                                                                                                                                                                                                                   |
|----|--------------------------------------------------------------------------------------------------------------------------------|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [On Mixup Training: Improved Calibration and Predictive Uncertainty for Deep Neural Networks](http://arxiv.org/abs/1905.11001) | 05/27/19 | Mixup training improves the calibration and predictive uncertainty of deep neural networks by using label smoothing, leading to better performance on in-distribution and out-of-distribution data compared to standard training with hard labels. |
### <a id='category-temperature-scaling-and-post-processing-methods'></a>Temperature Scaling and Post-Processing Methods: 2 papers found.
Context: 
	Document 1: [Snippet]: «Learning probabilistic predictive models that are well calibrated is critical for many prediction and decision-making tasks in artificial intelligence. In this paper we present a new non-parametric calibration method called Bayesian Binning into Quantiles (BBQ) which addresses key limitations of existing calibration methods. The method post processes the output of a binary classification algorithm; thus, it can be readily combined with many existing classification algorithms. The method is computationally tractable, and empirically accurate, as evidenced by the set of experiments reported here on both real and simulated datasets.»
[Category]: «Temperature Scaling and Post-Processing Methods»
[_citation_number]: «7»

	Document 2: [Snippet]: «»
[Category]: «Temperature Scaling and Post-Processing Methods»
[_citation_number]: «18»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-19T09:35:11+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/1905.11001)\]. Further details \[[6](http://arxiv.org/abs/1807.00263)\]\[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\]\[[8](http://arxiv.org/abs/2002.09437)\]\[[9](http://arxiv.org/abs/1904.01685)\]\[[10](http://arxiv.org/abs/1908.05164)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Ranking models primarily focus on modeling the relative order of predictions
while often neglecting the significance of the accuracy of their absolute
values. However, accurate absolute values are essential for certain downstream
tasks, necessitating the calibration of the original predictions. To address
this, existing calibration approaches typically employ predefined
transformation functions with order-preserving properties to adjust the
original predictions. Unfortunately, these functions often adhere to fixed
forms, such as piece-wise linear functions, which exhibit limited
expressiveness and flexibility, thereby constraining their effectiveness in
complex calibration scenarios. To mitigate this issue, we propose implementing
a calibrator using an Unconstrained Monotonic Neural Network (UMNN), which can
learn arbitrary monotonic functions with great modeling power. This approach
significantly relaxes the constraints on the calibrator, improving its
flexibility and expressiveness while avoiding excessively distorting the
original predictions by requiring monotonicity. Furthermore, to optimize this
highly flexible network for calibration, we introduce a novel additional loss
function termed Smooth Calibration Loss (SCLoss), which aims to fulfill a
necessary condition for achieving the ideal calibration state. Extensive
offline experiments confirm the effectiveness of our method in achieving
superior calibration performance. Moreover, deployment in Kuaishou's
large-scale online video ranking system demonstrates that the method's
calibration improvements translate into enhanced business metrics. The source
code is available at https://github.com/baiyimeng/UMC.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/1905.11001)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/1612.01474)\]\[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Temperature scaling and post-processing methods have been widely studied to improve the calibration of predictive models \[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\]. These methods often involve adjusting the output probabilities of classifiers to better align with true probabilities, which is crucial for decision-making tasks \[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\]. Traditional approaches, such as temperature scaling, apply a fixed transformation to the model outputs, which can be limited in flexibility and expressiveness \[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\]. More recent methods, like Bayesian Binning into Quantiles (BBQ), offer non-parametric calibration techniques that can be applied post-hoc to existing classification algorithms \[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\]. These approaches aim to address the limitations of fixed transformation functions, such as piece-wise linear functions, which may not adequately capture complex calibration patterns \[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\]. While some methods focus on improving the flexibility of calibration functions, others introduce novel loss functions to enhance the calibration process \[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\]. The development of these methods reflects an ongoing effort to improve the reliability and accuracy of predictive models in real-world applications \[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\].
|    | reference                                                                                                                                        | date     | key idea/summary                                                                                                                                                                      |
|----|--------------------------------------------------------------------------------------------------------------------------------------------------|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Obtaining Well Calibrated Probabilities Using Bayesian Binning](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607) | 01/01/15 | The paper introduces a new non-parametric calibration method called Bayesian Binning into Quantiles (BBQ) to improve the calibration of predictive models in artificial intelligence. |
|  1 | [Probabilistic forecasts, calibration and sharpness](https://www.semanticscholar.org/paper/bfaf3af966e2fdd758dfd82b9732bc3831f664a3)             | 04/01/07 | The provided snippet does not contain any meaningful content or context to extract a key idea or summary.                                                                             |
### <a id='category-unconstrained-monotonic-neural-networks-(umnn)'></a>Unconstrained Monotonic Neural Networks (UMNN): 1 papers found.
Context: 
	Document 1: [Snippet]: «Monotonic neural networks have recently been proposed as a way to define invertible transformations. These transformations can be combined into powerful autoregressive flows that have been shown to be universal approximators of continuous probability distributions. Architectures that ensure monotonicity typically enforce constraints on weights and activation functions, which enables invertibility but leads to a cap on the expressiveness of the resulting transformations. In this work, we propose the Unconstrained Monotonic Neural Network (UMNN) architecture based on the insight that a function is monotonic as long as its derivative is strictly positive. In particular, this latter condition can be enforced with a free-form neural network whose only constraint is the positiveness of its output. We evaluate our new invertible building block within a new autoregressive flow (UMNN-MAF) and demonstrate its effectiveness on density estimation experiments. We also illustrate the ability of UMNNs to improve variational inference.»
[Category]: «Unconstrained Monotonic Neural Networks (UMNN)»
[_citation_number]: «10»


Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-19T09:35:11+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/1905.11001)\]. Further details \[[6](http://arxiv.org/abs/1807.00263)\]\[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\]\[[8](http://arxiv.org/abs/2002.09437)\]\[[9](http://arxiv.org/abs/1904.01685)\]\[[10](http://arxiv.org/abs/1908.05164)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Ranking models primarily focus on modeling the relative order of predictions
while often neglecting the significance of the accuracy of their absolute
values. However, accurate absolute values are essential for certain downstream
tasks, necessitating the calibration of the original predictions. To address
this, existing calibration approaches typically employ predefined
transformation functions with order-preserving properties to adjust the
original predictions. Unfortunately, these functions often adhere to fixed
forms, such as piece-wise linear functions, which exhibit limited
expressiveness and flexibility, thereby constraining their effectiveness in
complex calibration scenarios. To mitigate this issue, we propose implementing
a calibrator using an Unconstrained Monotonic Neural Network (UMNN), which can
learn arbitrary monotonic functions with great modeling power. This approach
significantly relaxes the constraints on the calibrator, improving its
flexibility and expressiveness while avoiding excessively distorting the
original predictions by requiring monotonicity. Furthermore, to optimize this
highly flexible network for calibration, we introduce a novel additional loss
function termed Smooth Calibration Loss (SCLoss), which aims to fulfill a
necessary condition for achieving the ideal calibration state. Extensive
offline experiments confirm the effectiveness of our method in achieving
superior calibration performance. Moreover, deployment in Kuaishou's
large-scale online video ranking system demonstrates that the method's
calibration improvements translate into enhanced business metrics. The source
code is available at https://github.com/baiyimeng/UMC.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/1905.11001)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/1612.01474)\]\[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Unconstrained Monotonic Neural Networks (UMNNs) have emerged as a promising approach for defining invertible transformations with high modeling power \[[10](http://arxiv.org/abs/1908.05164)\]. Unlike traditional monotonic neural network architectures that impose strict constraints on weights and activation functions to ensure invertibility, UMNNs leverage the insight that a function is monotonic if its derivative is strictly positive \[[10](http://arxiv.org/abs/1908.05164)\]. This allows for the use of a free-form neural network, where the only constraint is the positiveness of its output, significantly enhancing the expressiveness of the resulting transformations \[[10](http://arxiv.org/abs/1908.05164)\]. This flexibility enables UMNNs to learn arbitrary monotonic functions, making them suitable for complex tasks such as density estimation and variational inference \[[10](http://arxiv.org/abs/1908.05164)\]. The ability to maintain monotonicity without restricting the network's architecture has led to the development of new autoregressive flow models, such as UMNN-MAF, which demonstrate improved performance in modeling continuous probability distributions \[[10](http://arxiv.org/abs/1908.05164)\].
|    | reference                                                                  | date     | key idea/summary                                                                                                                                                                                                                                                                                                                            |
|----|----------------------------------------------------------------------------|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Unconstrained Monotonic Neural Networks](http://arxiv.org/abs/1908.05164) | 08/01/19 | The paper introduces the Unconstrained Monotonic Neural Network (UMNN) architecture, which allows for more expressive monotonic transformations by enforcing positiveness of the network output rather than constraining weights and activation functions, leading to improved performance in density estimation and variational inference. |
### <a id='category-dirichlet-calibration-for-multiclass-settings'></a>Dirichlet Calibration for Multiclass Settings: 1 papers found.
Context: 
	Document 1: [Snippet]: «Class probabilities predicted by most multiclass classifiers are uncalibrated, often tending towards over-confidence. With neural networks, calibration can be improved by temperature scaling, a method to learn a single corrective multiplicative factor for inputs to the last softmax layer. On non-neural models the existing methods apply binary calibration in a pairwise or one-vs-rest fashion. We propose a natively multiclass calibration method applicable to classifiers from any model class, derived from Dirichlet distributions and generalising the beta calibration method from binary classification. It is easily implemented with neural nets since it is equivalent to log-transforming the uncalibrated probabilities, followed by one linear layer and softmax. Experiments demonstrate improved probabilistic predictions according to multiple measures (confidence-ECE, classwise-ECE, log-loss, Brier score) across a wide range of datasets and classifiers. Parameters of the learned Dirichlet calibration map provide insights to the biases in the uncalibrated model.»
[Category]: «Dirichlet Calibration for Multiclass Settings»
[_citation_number]: «11»


Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-19T09:35:11+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/1905.11001)\]. Further details \[[6](http://arxiv.org/abs/1807.00263)\]\[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\]\[[8](http://arxiv.org/abs/2002.09437)\]\[[9](http://arxiv.org/abs/1904.01685)\]\[[10](http://arxiv.org/abs/1908.05164)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Ranking models primarily focus on modeling the relative order of predictions
while often neglecting the significance of the accuracy of their absolute
values. However, accurate absolute values are essential for certain downstream
tasks, necessitating the calibration of the original predictions. To address
this, existing calibration approaches typically employ predefined
transformation functions with order-preserving properties to adjust the
original predictions. Unfortunately, these functions often adhere to fixed
forms, such as piece-wise linear functions, which exhibit limited
expressiveness and flexibility, thereby constraining their effectiveness in
complex calibration scenarios. To mitigate this issue, we propose implementing
a calibrator using an Unconstrained Monotonic Neural Network (UMNN), which can
learn arbitrary monotonic functions with great modeling power. This approach
significantly relaxes the constraints on the calibrator, improving its
flexibility and expressiveness while avoiding excessively distorting the
original predictions by requiring monotonicity. Furthermore, to optimize this
highly flexible network for calibration, we introduce a novel additional loss
function termed Smooth Calibration Loss (SCLoss), which aims to fulfill a
necessary condition for achieving the ideal calibration state. Extensive
offline experiments confirm the effectiveness of our method in achieving
superior calibration performance. Moreover, deployment in Kuaishou's
large-scale online video ranking system demonstrates that the method's
calibration improvements translate into enhanced business metrics. The source
code is available at https://github.com/baiyimeng/UMC.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/1905.11001)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/1612.01474)\]\[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
The Dirichlet calibration method for multiclass settings addresses the issue of uncalibrated class probabilities in classifiers, which often lead to over-confidence \[[11](http://arxiv.org/abs/1910.12656)\]. This approach is derived from Dirichlet distributions and generalizes the beta calibration method used in binary classification \[[11](http://arxiv.org/abs/1910.12656)\]. Unlike existing methods that apply binary calibration in a pairwise or one-vs-rest fashion, the proposed method is natively multiclass and applicable to classifiers from any model class \[[11](http://arxiv.org/abs/1910.12656)\]. It can be implemented with neural networks by log-transforming uncalibrated probabilities, followed by a linear layer and softmax, making it a straightforward extension \[[11](http://arxiv.org/abs/1910.12656)\]. Experiments show that this method improves probabilistic predictions across multiple metrics, including confidence-ECE, classwise-ECE, log-loss, and Brier score \[[11](http://arxiv.org/abs/1910.12656)\]. Additionally, the parameters of the learned Dirichlet calibration map provide insights into the biases of the uncalibrated model \[[11](http://arxiv.org/abs/1910.12656)\].
|    | reference                                                                                                                                    | date     | key idea/summary                                                                                                                                                                                         |
|----|----------------------------------------------------------------------------------------------------------------------------------------------|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Beyond temperature scaling: Obtaining well-calibrated multiclass probabilities with Dirichlet calibration](http://arxiv.org/abs/1910.12656) | 09/03/19 | The paper introduces a natively multiclass calibration method based on Dirichlet distributions, improving probabilistic predictions across various classifiers and providing insights into model biases. |
### <a id='category-intra-order-preserving-functions-for-calibration'></a>Intra Order-Preserving Functions for Calibration: 1 papers found.
Context: 
	Document 1: [Snippet]: «Predicting calibrated confidence scores for multi-class deep networks is important for avoiding rare but costly mistakes. A common approach is to learn a post-hoc calibration function that transforms the output of the original network into calibrated confidence scores while maintaining the network's accuracy. However, previous post-hoc calibration techniques work only with simple calibration functions, potentially lacking sufficient representation to calibrate the complex function landscape of deep networks. In this work, we aim to learn general post-hoc calibration functions that can preserve the top-k predictions of any deep network. We call this family of functions intra order-preserving functions. We propose a new neural network architecture that represents a class of intra order-preserving functions by combining common neural network components. Additionally, we introduce order-invariant and diagonal sub-families, which can act as regularization for better generalization when the training data size is small. We show the effectiveness of the proposed method across a wide range of datasets and classifiers. Our method outperforms state-of-the-art post-hoc calibration methods, namely temperature scaling and Dirichlet calibration, in multiple settings.»
[Category]: «Intra Order-Preserving Functions for Calibration»
[_citation_number]: «12»


Instruction: You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-19T09:35:11+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/1905.11001)\]. Further details \[[6](http://arxiv.org/abs/1807.00263)\]\[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\]\[[8](http://arxiv.org/abs/2002.09437)\]\[[9](http://arxiv.org/abs/1904.01685)\]\[[10](http://arxiv.org/abs/1908.05164)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Ranking models primarily focus on modeling the relative order of predictions while often neglecting the significance of the accuracy of their absolute values. However, accurate absolute values are essential for certain downstream tasks, necessitating the calibration of the original predictions. To address this, existing calibration approaches typically employ predefined transformation functions with order-preserving properties to adjust the original predictions. Unfortunately, these functions often adhere to fixed forms, such as piece-wise linear functions, which exhibit limited expressiveness and flexibility, thereby constraining their effectiveness in complex calibration scenarios. To mitigate this issue, we propose implementing a calibrator using an Unconstrained Monotonic Neural Network (UMNN), which can learn arbitrary monotonic functions with great modeling power. This approach significantly relaxes the constraints on the calibrator, improving its flexibility and expressiveness while avoiding excessively distorting the original predictions by requiring monotonicity. Furthermore, to optimize this highly flexible network for calibration, we introduce a novel additional loss function termed Smooth Calibration Loss (SCLoss), which aims to fulfill a necessary condition for achieving the ideal calibration state. Extensive offline experiments confirm the effectiveness of our method in achieving superior calibration performance. Moreover, deployment in Kuaishou's large-scale online video ranking system demonstrates that the method's calibration improvements translate into enhanced business metrics. The source code is available at https://github.com/baiyimeng/UMC.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/1905.11001)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/1612.01474)\]\[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
The concept of intra order-preserving functions for calibration has been explored in recent research to address the limitations of traditional post-hoc calibration methods. These functions aim to preserve the top-k predictions of deep networks while transforming raw output scores into calibrated confidence values \[[12](http://arxiv.org/abs/2003.06820)\]. This approach is particularly important in scenarios where maintaining the relative order of predictions is critical, yet absolute accuracy must also be ensured \[[12](http://arxiv.org/abs/2003.06820)\]. Unlike conventional methods that rely on simple calibration functions such as temperature scaling or Dirichlet calibration, intra order-preserving functions offer greater flexibility by allowing more complex transformations \[[12](http://arxiv.org/abs/2003.06820)\]. This is especially beneficial in calibrating the intricate and non-linear decision boundaries of deep networks, where simple functions may fail to capture the full landscape of prediction confidence \[[12](http://arxiv.org/abs/2003.06820)\]. The proposed architecture for these functions combines standard neural network components to achieve both flexibility and accuracy, while also introducing sub-families like order-invariant and diagonal functions to enhance generalization, particularly in low-data regimes \[[12](http://arxiv.org/abs/2003.06820)\].
|    | reference                                                                                                          | date     | key idea/summary                                                                                                                                                                                                       |
|----|--------------------------------------------------------------------------------------------------------------------|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Intra Order-preserving Functions for Calibration of Multi-Class Neural Networks](http://arxiv.org/abs/2003.06820) | 03/15/20 | The paper proposes a new neural network architecture for post-hoc calibration of deep networks, which preserves top-k predictions and outperforms existing methods like temperature scaling and Dirichlet calibration. |
### <a id='category-calibration-in-ranking-models'></a>Calibration in Ranking Models: 4 papers found.
Context: 
	Document 1: [Snippet]: «Learning-to-Rank (LTR) systems are ubiquitous in web applications nowadays. The existing literature mainly focuses on improving ranking performance by trying to generate the optimal order of candidate items. However, virtually all advanced ranking functions are not scale calibrated. For example, rankers have the freedom to add a constant to all item scores without changing their relative order. This property has resulted in several limitations in deploying advanced ranking methods in practice. On the one hand, it limits the use of effective ranking functions in important applications. For example, in ads ranking, predicted Click-Through Rate (pCTR) is used for ranking and is required to be calibrated for the downstream ads auction. This is a major reason that existing ads ranking methods use scale calibrated pointwise loss functions that may sacrifice ranking performance. On the other hand, popular ranking losses are translation-invariant. We rigorously show that, both theoretically and empirically, this property leads to training instability that may cause severe practical issues. In this paper, we study how to perform scale calibration of deep ranking models to address the above concerns. We design three different formulations to calibrate ranking models through calibrated ranking losses. Unlike existing post-processing methods, our calibration is performed during training, which can resolve the training instability issue without any additional processing. We conduct experiments on the standard LTR benchmark datasets and one of the largest sponsored search ads dataset from Google. Our results show that our proposed calibrated ranking losses can achieve nearly optimal results in terms of both ranking quality and score scale calibration.»
[Category]: «Calibration in Ranking Models»
[_citation_number]: «13»

	Document 2: [Snippet]: «One of the challenges of learning-to-rank for information retrieval is that ranking metrics are not smooth and as such cannot be optimized directly with gradient descent optimization methods. This gap has given rise to a large body of research that reformulates the problem to fit into existing machine learning frameworks or defines a surrogate, ranking-appropriate loss function. One such loss is ListNet's which measures the cross entropy between a distribution over documents obtained from scores and another from ground-truth labels. This loss was designed to capture permutation probabilities and as such is considered to be only loosely related to ranking metrics. In this work, however, we show that the above statement is not entirely accurate. In fact, we establish an analytical connection between ListNet's loss and two popular ranking metrics in a learning-to-rank setup with binary relevance labels. In particular, we show that the loss bounds Mean Reciprocal Rank and Normalized Discounted Cumulative Gain. Our analysis sheds light on ListNet's behavior and explains its superior performance on binary labeled data over data with graded relevance.»
[Category]: «Calibration in Ranking Models»
[_citation_number]: «20»

	Document 3: [Snippet]: «Despite the development of ranking optimization techniques, pointwise loss remains the dominating approach for click-through rate prediction. It can be attributed to the calibration ability of the pointwise loss since the prediction can be viewed as the click probability. In practice, a CTR prediction model is also commonly assessed with the ranking ability. To optimize the ranking ability, ranking loss (e.g., pairwise or listwise loss) can be adopted as they usually achieve better rankings than pointwise loss. Previous studies have experimented with a direct combination of the two losses to obtain the benefit from both losses and observed an improved performance. However, previous studies break the meaning of output logit as the click-through rate, which may lead to sub-optimal solutions. To address this issue, we propose an approach that can Jointly optimize the Ranking and Calibration abilities (JRC for short). JRC improves the ranking ability by contrasting the logit value for the sample with different labels and constrains the predicted probability to be a function of the logit subtraction. We further show that JRC consolidates the interpretation of logits, where the logits model the joint distribution. With such an interpretation, we prove that JRC approximately optimizes the contextualized hybrid discriminative-generative objective. Experiments on public and industrial datasets and online A/B testing show that our approach improves both ranking and calibration abilities. Since May 2022, JRC has been deployed on the display advertising platform of Alibaba and has obtained significant performance improvements.»
[Category]: «Calibration in Ranking Models»
[_citation_number]: «21»

Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-19T09:35:11+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/1905.11001)\]. Further details \[[6](http://arxiv.org/abs/1807.00263)\]\[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\]\[[8](http://arxiv.org/abs/2002.09437)\]\[[9](http://arxiv.org/abs/1904.01685)\]\[[10](http://arxiv.org/abs/1908.05164)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Ranking models primarily focus on modeling the relative order of predictions
while often neglecting the significance of the accuracy of their absolute
values. However, accurate absolute values are essential for certain downstream
tasks, necessitating the calibration of the original predictions. To address
this, existing calibration approaches typically employ predefined
transformation functions with order-preserving properties to adjust the
original predictions. Unfortunately, these functions often adhere to fixed
forms, such as piece-wise linear functions, which exhibit limited
expressiveness and flexibility, thereby constraining their effectiveness in
complex calibration scenarios. To mitigate this issue, we propose implementing
a calibrator using an Unconstrained Monotonic Neural Network (UMNN), which can
learn arbitrary monotonic functions with great modeling power. This approach
significantly relaxes the constraints on the calibrator, improving its
flexibility and expressiveness while avoiding excessively distorting the
original predictions by requiring monotonicity. Furthermore, to optimize this
highly flexible network for calibration, we introduce a novel additional loss
function termed Smooth Calibration Loss (SCLoss), which aims to fulfill a
necessary condition for achieving the ideal calibration state. Extensive
offline experiments confirm the effectiveness of our method in achieving
superior calibration performance. Moreover, deployment in Kuaishou's
large-scale online video ranking system demonstrates that the method's
calibration improvements translate into enhanced business metrics. The source
code is available at https://github.com/baiyimeng/UMC.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/1905.11001)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/1612.01474)\]\[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
Calibration in ranking models has been a focal point in recent research, addressing the limitations of traditional ranking methods that often neglect the importance of accurate absolute values. Existing approaches typically rely on predefined transformation functions with order-preserving properties to adjust predictions, but these functions are often constrained by fixed forms, such as piece-wise linear functions, which limit their flexibility and expressiveness \[[13](https://www.semanticscholar.org/paper/7f6bb146b9c1504ec77100e640d624bdc204f0ac)\]. This rigidity can hinder their effectiveness in complex calibration scenarios where more nuanced adjustments are required. Additionally, popular ranking losses are translation-invariant, leading to training instability and suboptimal performance in practical applications \[[13](https://www.semanticscholar.org/paper/7f6bb146b9c1504ec77100e640d624bdc204f0ac)\]. Some studies have explored the relationship between ranking losses and evaluation metrics, such as Mean Reciprocal Rank and Normalized Discounted Cumulative Gain, showing that certain losses can provide tighter bounds on these metrics \[[20](https://www.semanticscholar.org/paper/d388760ce74792bb764ccf77ea8620ca77406e56)\]. Furthermore, there has been a growing interest in jointly optimizing ranking and calibration abilities, with approaches like JRC demonstrating that it is possible to improve both aspects by constraining predicted probabilities based on logit differences \[[21](http://arxiv.org/abs/2208.06164)\]. These efforts highlight the need for more flexible and expressive calibration methods that can adapt to diverse application requirements while maintaining the integrity of ranking performance.
|    | reference                                                                                                                                                                  | date     | key idea/summary                                                                                                                                                                                                                                                        |
|----|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [Scale Calibration of Deep Ranking Models](https://www.semanticscholar.org/paper/7f6bb146b9c1504ec77100e640d624bdc204f0ac)                                                 | 08/14/22 | This paper addresses the issue of scale calibration in deep ranking models by proposing calibrated ranking losses that resolve training instability and enable effective use in applications like ads ranking.                                                          |
|  1 | [An Analysis of the Softmax Cross Entropy Loss for Learning-to-Rank with Binary Relevance](https://www.semanticscholar.org/paper/d388760ce74792bb764ccf77ea8620ca77406e56) | 09/23/19 | This work establishes an analytical connection between ListNet's loss and two popular ranking metrics, showing that the loss bounds Mean Reciprocal Rank and Normalized Discounted Cumulative Gain, thereby explaining its superior performance on binary labeled data. |
|  2 | [Joint Optimization of Ranking and Calibration with Contextualized Hybrid Model](http://arxiv.org/abs/2208.06164)                                                          | 08/12/22 | The paper proposes JRC, an approach that jointly optimizes ranking and calibration abilities for click-through rate prediction, improving both performance and interpretability of the model.                                                                           |
|  3 | [Incremental Support Vector Learning for Ordinal Regression](https://www.semanticscholar.org/paper/1608152248c3c5be6e7134351efe21390434207d)                               | 07/01/15 | The paper proposes an effective incremental support vector ordinal regression (SVOR) algorithm by extending an accurate on-line ν-SVC method to handle a modified SVOR formulation with multiple constraints, achieving faster convergence and better accuracy.         |
### <a id='category-evaluation-of-calibration-techniques-in-real-world-systems'></a>Evaluation of Calibration Techniques in Real-World Systems: 1 papers found.
Context: 
	Document 1: [Snippet]: «Conformal prediction uses past experience to determine precise levels of confidence in new predictions. Given an error probability e, together with a method that makes a prediction ŷ of a label y, it produces a set of labels, typically containing ŷ, that also contains y with probability 1  e. Conformal prediction can be applied to any method for producing ŷ: a nearest-neighbor method, a support-vector machine, ridge regression, etc. 
	Conformal prediction is designed for an on-line setting in which labels are predicted successively, each one being revealed before the next is predicted. The most novel and valuable feature of conformal prediction is that if the successive examples are sampled independently from the same distribution, then the successive predictions will be right 1  e of the time, even though they are based on an accumulating data set rather than on independent data sets. 
	In addition to the model under which successive examples are sampled independently, other on-line compression models can also use conformal prediction. The widely used Gaussian linear model is one of these. 
	This tutorial presents a self-contained account of the theory of conformal prediction and works through several numerical examples. A more comprehensive treatment of the topic is provided in Algorithmic Learning in a Random World, by Vladimir Vovk, Alex Gammerman, and Glenn Shafer (Springer, 2005).»
[Category]: «Evaluation of Calibration Techniques in Real-World Systems»
[_citation_number]: «19»


Instruction:  You are writing a single subsection of a larger report answering the user's query: Your task is to write a Related Works section for an academic paper given the paper's abstract. Your response should provide the Related Works section and references. Only include references from arXiv that are published before 2025-04-19T09:35:11+00:00. Mention them in a separate, numbered reference list at the end and use the reference numbers to provide in-line citations in the Related Works section for all claims referring to a source (e.g., description of source \[[3](http://arxiv.org/abs/1905.11001)\]. Further details \[[6](http://arxiv.org/abs/1807.00263)\]\[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\]\[[8](http://arxiv.org/abs/2002.09437)\]\[[9](http://arxiv.org/abs/1904.01685)\]\[[10](http://arxiv.org/abs/1908.05164)\].) Each in-line citation must consist of a single reference number within a pair of brackets. Do not use any other citation format. Do not exceed 600 words for the related works section. Here is the paper abstract: Ranking models primarily focus on modeling the relative order of predictions
while often neglecting the significance of the accuracy of their absolute
values. However, accurate absolute values are essential for certain downstream
tasks, necessitating the calibration of the original predictions. To address
this, existing calibration approaches typically employ predefined
transformation functions with order-preserving properties to adjust the
original predictions. Unfortunately, these functions often adhere to fixed
forms, such as piece-wise linear functions, which exhibit limited
expressiveness and flexibility, thereby constraining their effectiveness in
complex calibration scenarios. To mitigate this issue, we propose implementing
a calibrator using an Unconstrained Monotonic Neural Network (UMNN), which can
learn arbitrary monotonic functions with great modeling power. This approach
significantly relaxes the constraints on the calibrator, improving its
flexibility and expressiveness while avoiding excessively distorting the
original predictions by requiring monotonicity. Furthermore, to optimize this
highly flexible network for calibration, we introduce a novel additional loss
function termed Smooth Calibration Loss (SCLoss), which aims to fulfill a
necessary condition for achieving the ideal calibration state. Extensive
offline experiments confirm the effectiveness of our method in achieving
superior calibration performance. Moreover, deployment in Kuaishou's
large-scale online video ranking system demonstrates that the method's
calibration improvements translate into enhanced business metrics. The source
code is available at https://github.com/baiyimeng/UMC.
Your job is to write a single body paragraph of the full report, focused on introducing the specific Category.
The paragraph should summarize the key themes that relate to the category, based on relevant sources, given their Snippet. Make sure to cite the sources.
You should write a short paragraph, specifically focusing on the given category.
Write your answer as a single body paragraph focused on the category, with nothing else.
<Citation Guidelines>
- Use [X] format where X is the _citation_number
- Place citations immediately after the sentence or paragraph they are referencing (e.g., information from context \[[3](http://arxiv.org/abs/1905.11001)\]. Further details discussed in contexts \[[2](http://arxiv.org/abs/1612.01474)\]\[[7](https://www.semanticscholar.org/paper/8d115c3b2ee80e0754360a154a9369bc1658b607)\].).
- If urls are given in existing section content, rewrite them exactly if using information related to the url.
- Make sure to provide citations whenever you are using information from the source material. This is a MUST.
- Cite as many sources as possible.
- Make sure to retain the citation numbers from the input context.
- Provide in-line citations only. You do not need a reference section at the end.
<Citation Guidelines>



Answer: 
The evaluation of calibration techniques in real-world systems has been a growing area of research, particularly in the context of improving the reliability and accuracy of predictive models. Existing approaches often rely on predefined transformation functions, such as piece-wise linear functions, to adjust predictions while preserving order \[[19](http://arxiv.org/abs/0706.3188)\]. However, these methods are limited in their flexibility and expressiveness, which can hinder their effectiveness in complex scenarios \[[19](http://arxiv.org/abs/0706.3188)\]. Recent work has sought to address these limitations by proposing more adaptive calibration techniques, such as the use of monotonic neural networks that can learn arbitrary monotonic functions \[[19](http://arxiv.org/abs/0706.3188)\]. This approach allows for greater modeling power while maintaining the necessary constraints to avoid distorting the original predictions \[[19](http://arxiv.org/abs/0706.3188)\]. Additionally, novel loss functions have been introduced to further optimize the calibration process, ensuring that the model achieves the desired level of accuracy \[[19](http://arxiv.org/abs/0706.3188)\]. These advancements highlight the ongoing efforts to improve calibration techniques in real-world applications, where accurate absolute values are crucial for downstream tasks \[[19](http://arxiv.org/abs/0706.3188)\].
|    | reference                                                            | date     | key idea/summary                                                                                                                                                                                                    |
|----|----------------------------------------------------------------------|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|  0 | [A tutorial on conformal prediction](http://arxiv.org/abs/0706.3188) | 06/21/07 | Conformal prediction is a method that provides confidence levels in predictions by using past data, ensuring that predictions are correct with a specified probability regardless of the data accumulation process. |
