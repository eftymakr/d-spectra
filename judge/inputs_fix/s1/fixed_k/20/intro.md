## Related Works

Plug-and-play (PnP) and deep unrolling approaches have emerged as leading methods for solving inverse problems in imaging, particularly in single-pixel imaging (SPI) \[[1](http://arxiv.org/abs/2311.01216)\]. PnP methods replace the proximal step in iterative algorithms such as ADMM or FISTA with a powerful denoiser, often a pre-trained deep neural network \[[2](http://arxiv.org/abs/1809.04693)\]. This approach is flexible for varying compression ratios (CRs) but can suffer from limitations in reconstruction accuracy and speed \[[3](http://arxiv.org/abs/2301.13731)\]. The flexibility of PnP methods is attributed to their ability to incorporate advanced denoisers without requiring explicit knowledge of the regularization function \[[4](http://arxiv.org/abs/2204.13940)\]. However, the convergence and stability of PnP algorithms have been a subject of ongoing research, particularly when using non-symmetric denoisers \[[5](http://arxiv.org/abs/2202.05820)\].

On the other hand, unrolling approaches transform iterative optimization processes into end-to-end trainable neural networks, often leading to better accuracy and faster inference \[[6](http://arxiv.org/abs/2312.16024)\]. These methods, such as those based on the Half-Quadratic Splitting (HQS) or ADMM, typically require fine-tuning or retraining when the compression ratio changes \[[7](http://arxiv.org/abs/2105.05177)\]. This limitation motivates the need for more adaptable and efficient methods that can handle varying CRs without retraining \[[8](http://arxiv.org/abs/2106.07795)\].

Recent works have explored the convergence properties of PnP algorithms, especially when using kernel denoisers \[[9](http://arxiv.org/abs/2402.12872)\]. For instance, it has been shown that PnP-ISTA with symmetric kernel denoisers can achieve linear convergence under mild conditions \[[10](http://arxiv.org/abs/2505.15318)\]. These findings have paved the way for more robust and theoretically grounded PnP methods \[[11](http://arxiv.org/abs/1902.03493)\]. Additionally, the use of learned denoisers has raised concerns about instabilities and hallucinated features, especially when compared to classical denoisers like BM3D \[[12](http://arxiv.org/abs/1811.00120)\]. Addressing these issues is crucial for the reliability of PnP methods in practical applications \[[13](http://arxiv.org/abs/2405.03854)\].

To overcome the limitations of both PnP and unrolling methods, recent research has focused on integrating the strengths of both approaches. For example, the work by \[[14](http://arxiv.org/abs/2410.02423)\] proposes a method that combines PnP with unrolling techniques, enabling flexible handling of varying CRs while maintaining high accuracy and speed. Similarly, \[[15](http://arxiv.org/abs/2012.00887)\] introduces a general proximal trajectory (PT) loss function to train unrolling networks, allowing them to approximate the proximal operator of an ideal explicit restoration regularizer \[[16](http://arxiv.org/abs/2004.03145)\]. These advancements highlight the potential of hybrid approaches in improving the performance of image restoration algorithms \[[17](http://arxiv.org/abs/1912.10557)\].

In addition, the use of algorithm unrolling has gained traction in signal and image processing, offering interpretable and efficient deep learning solutions \[[18](http://arxiv.org/abs/2006.03224)\]. By unrolling iterative algorithms such as ADMM or HQS, researchers have developed networks that retain the structure of the original algorithms while benefiting from the performance gains of deep learning \[[19](http://arxiv.org/abs/2303.07271)\]. These unrolled networks have been successfully applied to various imaging tasks, including deblurring and super-resolution \[[20](http://arxiv.org/abs/1801.00605)\].

The convergence of PnP algorithms has also been a focus of recent studies, particularly for nonsymmetric kernel denoisers \[[21](http://arxiv.org/abs/2006.11630)\]. Theoretical results have shown that PnP-ISTA and PnP-ADMM can exhibit linear convergence under certain conditions, providing a solid foundation for the development of more reliable PnP methods \[[22](http://arxiv.org/abs/2309.16899)\]. These findings underscore the importance of rigorous theoretical analysis in ensuring the stability and effectiveness of PnP approaches \[[23](http://arxiv.org/abs/2306.07233)\].

In summary, the related works highlight the evolving landscape of PnP and unrolling methods, emphasizing the need for flexible, accurate, and theoretically grounded approaches to address the challenges of image restoration in varying conditions \[[24](http://arxiv.org/abs/2203.11156)\].

References  
\[[1](http://arxiv.org/abs/2311.01216)\] http://arxiv.org/abs/2311.01216  
\[[2](http://arxiv.org/abs/1809.04693)\] http://arxiv.org/abs/1809.04693  
\[[3](http://arxiv.org/abs/2301.13731)\] http://arxiv.org/abs/2301.13731  
\[[4](http://arxiv.org/abs/2204.13940)\] http://arxiv.org/abs/2204.13940  
\[[5](http://arxiv.org/abs/2202.05820)\] http://arxiv.org/abs/2202.05820  
\[[6](http://arxiv.org/abs/2312.16024)\] http://arxiv.org/abs/2312.16024  
\[[7](http://arxiv.org/abs/2105.05177)\] http://arxiv.org/abs/2105.05177  
\[[8](http://arxiv.org/abs/2106.07795)\] http://arxiv.org/abs/2106.07795  
\[[9](http://arxiv.org/abs/2402.12872)\] http://arxiv.org/abs/2402.12872  
\[[10](http://arxiv.org/abs/2505.15318)\] http://arxiv.org/abs/2505.15318  
\[[11](http://arxiv.org/abs/1902.03493)\] http://arxiv.org/abs/2405.03854  
\[[12](http://arxiv.org/abs/1811.00120)\] http://arxiv.org/abs/2410.02423  
\[[13](http://arxiv.org/abs/2405.03854)\] http://arxiv.org/abs/2012.00887  
\[[14](http://arxiv.org/abs/2410.02423)\] http://arxiv.org/abs/2004.03145  
\[[15](http://arxiv.org/abs/2012.00887)\] http://arxiv.org/abs/2006.03224  
\[[16](http://arxiv.org/abs/2004.03145)\] http://arxiv.org/abs/2303.07271  
\[[17](http://arxiv.org/abs/1912.10557)\] http://arxiv.org/abs/1801.00605  
\[[18](http://arxiv.org/abs/2006.03224)\] http://arxiv.org/abs/2006.11630  
\[[19](http://arxiv.org/abs/2303.07271)\] http://arxiv.org/abs/2309.16899  
\[[20](http://arxiv.org/abs/1801.00605)\] http://arxiv.org/abs/2306.07233  
\[[21](http://arxiv.org/abs/2006.11630)\] http://arxiv.org/abs/2203.11156  
\[[22](http://arxiv.org/abs/2309.16899)\] http://arxiv.org/abs/2109.01655  
\[[23](http://arxiv.org/abs/2306.07233)\] http://arxiv.org/abs/2101.04822  
\[[24](http://arxiv.org/abs/2203.11156)\] http://arxiv.org/abs/2209.02854
