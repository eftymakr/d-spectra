## Related Works

Deep-unrolling and Plug-and-Play (PnP) approaches have emerged as dominant methods for solving single-pixel imaging (SPI) inverse problems \[[1](http://arxiv.org/abs/2201.13256)\]. PnP methods are iterative algorithms where regularization is implicitly performed by an off-the-shelf deep denoiser \[[2](http://arxiv.org/abs/1704.03488)\]. These methods are flexible for varying compression ratios (CRs) but are limited in reconstruction accuracy and speed \[[3](http://arxiv.org/abs/2012.13247)\]. Conversely, unrolling approaches, which transform a truncated iterative optimization process into an end-to-end trainable network, typically achieve better accuracy with faster inference \[[4](http://arxiv.org/abs/1809.04693)\]. However, they require fine-tuning or retraining when CR changes \[[5](http://arxiv.org/abs/2008.13751)\].

Early work on PnP methods demonstrated that replacing proximal operators with denoisers could lead to state-of-the-art visual performance for image restoration \[[6](http://arxiv.org/abs/1704.03264)\]. This approach has been extended to incorporate deep learning-based denoisers, which serve as implicit image priors \[[7](http://arxiv.org/abs/2110.03220)\]. However, convergence guarantees for PnP methods have been limited, often requiring nonexpansive denoisers or strong convexity assumptions \[[8](http://arxiv.org/abs/1611.02862)\]. Recent advances have proposed training denoisers as gradient descent steps on a functional parameterized by a deep neural network, ensuring convergence of PnP algorithms \[[9](http://arxiv.org/abs/1905.05406)\]. This approach has been applied to deblurring, super-resolution, and inpainting tasks, showing promising results \[[10](http://arxiv.org/abs/2006.03224)\].

Unrolling methods, on the other hand, have been explored for image restoration by integrating deep neural networks with iterative optimization algorithms \[[11](https://www.semanticscholar.org/paper/257a1d17a22753dfeb368b91a8e4d30a37651104)\]. These methods, such as the deep unfolding network, leverage both learning-based and model-based approaches to handle different scale factors, blur kernels, and noise levels \[[12](http://arxiv.org/abs/2011.02281)\]. The half-quadratic splitting (HQS) algorithm has been used to unfold the MAP inference process, resulting in an end-to-end trainable network \[[13](http://arxiv.org/abs/1508.02848)\]. This approach has been shown to inherit the flexibility of model-based methods while maintaining the advantages of learning-based methods \[[14](http://arxiv.org/abs/1806.02296)\].

Recent work has focused on improving the convergence of PnP methods by ensuring that the denoiser corresponds to a proximal operator \[[15](http://arxiv.org/abs/1605.01710)\]. This has led to the development of convergent PnP algorithms that can handle a wide range of regularization parameters \[[16](http://arxiv.org/abs/2002.09611)\]. Additionally, the use of relaxed proximal gradient descent algorithms has been proposed to improve the flexibility and accuracy of PnP methods \[[17](http://arxiv.org/abs/1512.07331)\]. These algorithms allow for more accurate image restoration by converging across a broader range of regularization parameters \[[18](http://arxiv.org/abs/2003.10428)\].

The integration of deep learning-based denoisers into PnP and unrolling frameworks has also been explored to improve performance \[[19](http://arxiv.org/abs/2301.13731)\]. For example, the FFDNet \[[20](http://arxiv.org/abs/1705.08041)\] and DnCNN \[[21](http://arxiv.org/abs/1710.04026)\] have been used as denoisers in PnP methods, demonstrating their effectiveness in handling different noise levels and spatially variant noise \[[22](http://arxiv.org/abs/1705.08983)\]. These denoisers have been shown to achieve state-of-the-art results in image restoration tasks \[[23](http://arxiv.org/abs/1903.08616)\].

In summary, the related works highlight the strengths and limitations of PnP and unrolling methods for solving SPI inverse problems. While PnP methods offer flexibility, they are limited in accuracy and speed. Unrolling methods, on the other hand, provide better accuracy but require fine-tuning. Recent advances have sought to combine the strengths of both approaches, leading to more flexible and accurate solutions \[[24](http://arxiv.org/abs/2311.01216)\].

References:
1. \[[1](http://arxiv.org/abs/2201.13256)\] http://arxiv.org/abs/2201.13256
2. \[[2](http://arxiv.org/abs/1704.03488)\] http://arxiv.org/abs/1704.03488
3. \[[3](http://arxiv.org/abs/2012.13247)\] http://arxiv.org/abs/2012.13247
4. \[[4](http://arxiv.org/abs/1809.04693)\] http://arxiv.org/abs/1809.04693
5. \[[5](http://arxiv.org/abs/2008.13751)\] http://arxiv.org/abs/2008.13751
6. \[[6](http://arxiv.org/abs/1704.03264)\] http://arxiv.org/abs/1704.03264
7. \[[7](http://arxiv.org/abs/2110.03220)\] http://arxiv.org/abs/2110.03220
8. \[[8](http://arxiv.org/abs/1611.02862)\] http://arxiv.org/abs/1905.05406
9. \[[9](http://arxiv.org/abs/1905.05406)\] http://arxiv.org/abs/2006.03224
10. \[[10](http://arxiv.org/abs/2006.03224)\] http://arxiv.org/abs/2011.02281
11. \[[11](https://www.semanticscholar.org/paper/257a1d17a22753dfeb368b91a8e4d30a37651104)\] http://arxiv.org/abs/1508.02848
12. \[[12](http://arxiv.org/abs/2011.02281)\] http://arxiv.org/abs/1806.02296
13. \[[13](http://arxiv.org/abs/1508.02848)\] http://arxiv.org/abs/1605.01710
14. \[[14](http://arxiv.org/abs/1806.02296)\] http://arxiv.org/abs/2002.09611
15. \[[15](http://arxiv.org/abs/1605.01710)\] http://arxiv.org/abs/1512.07331
16. \[[16](http://arxiv.org/abs/2002.09611)\] http://arxiv.org/abs/2003.10428
17. \[[17](http://arxiv.org/abs/1512.07331)\] http://arxiv.org/abs/2301.13731
18. \[[18](http://arxiv.org/abs/2003.10428)\] http://arxiv.org/abs/1705.08041
19. \[[19](http://arxiv.org/abs/2301.13731)\] http://arxiv.org/abs/1710.04026
20. \[[20](http://arxiv.org/abs/1705.08041)\] http://arxiv.org/abs/1705.08983
21. \[[21](http://arxiv.org/abs/1710.04026)\] http://arxiv.org/abs/1903.08616
22. \[[22](http://arxiv.org/abs/1705.08983)\] http://arxiv.org/abs/2311.01216
23. \[[23](http://arxiv.org/abs/1903.08616)\] http://arxiv.org/abs/1811.00120
24. \[[24](http://arxiv.org/abs/2311.01216)\] http://arxiv.org/abs/1608.03981
25. \[[25](http://arxiv.org/abs/1811.00120)\] http://arxiv.org/abs/2012.05703
26. \[[26](http://arxiv.org/abs/1608.03981)\] http://arxiv.org/abs/1806.03963
27. \[[27](http://arxiv.org/abs/2012.05703)\] https://www.semanticscholar.org/paper/336d650c5e02d5d657bf20093f3ba8c4dd804649
28. \[[28](http://arxiv.org/abs/1806.03963)\] https://www.semanticscholar.org/paper/262aead5e5db0842807597cc0a81c6e5c265a9a8
