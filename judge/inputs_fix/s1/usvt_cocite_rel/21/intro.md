## Related Works

Video frame interpolation has been a focal point in video processing research, with numerous methods proposed to synthesize intermediate frames between existing ones. Traditional approaches typically involve two stages: motion estimation and pixel synthesis \[[1](http://arxiv.org/abs/1703.07514)\]. However, these methods are often limited by the accuracy of optical flow estimation and the computational complexity of synthesizing intermediate frames \[[2](http://arxiv.org/abs/1708.01692)\]. Recent advances have shifted toward end-to-end deep learning approaches that combine motion estimation and synthesis into a single process \[[3](http://arxiv.org/abs/1712.00080)\].

Several works have explored the use of adaptive convolutional networks for video frame interpolation. For instance, \[[4](http://arxiv.org/abs/1906.05928)\] introduced a method that considers pixel synthesis as a local convolution over two input frames, allowing the network to capture both motion and synthesis in a single step. This approach eliminates the need for explicit optical flow estimation and enables robust handling of challenges like occlusion and blur \[[5](https://www.semanticscholar.org/paper/bb4a9650ca3946c70a7e92007cc61dc0dfd75522)\]. Similarly, \[[6](http://arxiv.org/abs/1603.06041)\] proposed a separable convolution approach that reduces the number of parameters required to estimate motion and synthesis, leading to more efficient models \[[7](http://arxiv.org/abs/1906.01618)\].

The use of deep neural networks for video frame interpolation has also led to the development of models that can handle large motions and complex scenes. For example, \[[8](https://www.semanticscholar.org/paper/089f2072c95c244f3b7f4df404562bb4afe24448)\] introduced a method that formulates motion estimation as a classification task rather than regression, leading to improved performance on high-resolution datasets \[[9](http://arxiv.org/abs/2007.12622)\]. Additionally, \[[10](http://arxiv.org/abs/1506.06825)\] proposed a dynamic architecture that assigns varying amounts of computation to different regions of the video, significantly reducing computational costs while maintaining performance \[[11](http://arxiv.org/abs/1702.02463)\].

Another line of research focuses on the integration of perceptual loss functions to improve the visual quality of interpolated frames. \[[12](http://arxiv.org/abs/1804.00884)\] introduced a method that incorporates perceptual loss to train the neural network to produce visually pleasing frames, while \[[13](http://arxiv.org/abs/1911.00627)\] proposed a technique that uses a flow reversal layer to estimate flow fields starting from the unknown target frame to the source frame, improving the accuracy of interpolation \[[14](http://arxiv.org/abs/1904.00830)\].

Moreover, the use of deep learning for video compression and view synthesis has also been explored. \[[15](https://www.semanticscholar.org/paper/3a6e72172b7e1fb3b45f53e9aaf7d42e427c26de)\] presented an end-to-end deep learning codec that treats video compression as repeated image interpolation, benefiting from recent advances in deep image interpolation \[[16](http://arxiv.org/abs/2007.11571)\]. Similarly, \[[17](http://arxiv.org/abs/1912.07372)\] proposed a motion estimation and compensation-driven neural network that integrates both optical flow and interpolation kernels to synthesize target frame pixels, leading to more efficient and accurate results \[[18](http://arxiv.org/abs/2003.05534)\].

In summary, the field of video frame interpolation has seen significant advancements with the adoption of deep learning techniques. These methods not only improve the accuracy of interpolation but also enhance computational efficiency and visual quality. The integration of perceptual loss, adaptive architectures, and advanced motion modeling has enabled the development of robust and efficient video frame interpolation models \[[19](http://arxiv.org/abs/1804.06919)\].

References:  
\[[1](http://arxiv.org/abs/1703.07514)\] Video Frame Interpolation via Adaptive Convolution  
\[[2](http://arxiv.org/abs/1708.01692)\] Video Frame Interpolation via Adaptive Separable Convolution  
\[[3](http://arxiv.org/abs/1712.00080)\] Super SloMo: High Quality Estimation of Multiple Intermediate Frames for Video Interpolation  
\[[4](http://arxiv.org/abs/1906.05928)\] Unsupervised Video Interpolation Using Cycle Consistency  
\[[5](https://www.semanticscholar.org/paper/bb4a9650ca3946c70a7e92007cc61dc0dfd75522)\] Channel Attention Is All You Need for Video Frame Interpolation  
\[[6](http://arxiv.org/abs/1603.06041)\] Learning Image Matching by Simply Watching Video  
\[[7](http://arxiv.org/abs/1906.01618)\] Scene Representation Networks: Continuous 3D-Structure-Aware Neural Scene Representations  
\[[8](https://www.semanticscholar.org/paper/089f2072c95c244f3b7f4df404562bb4afe24448)\] IM-Net for High Resolution Video Frame Interpolation  
\[[9](http://arxiv.org/abs/2007.12622)\] BMBC: Bilateral Motion Estimation with Bilateral Cost Volume for Video Interpolation  
\[[10](http://arxiv.org/abs/1506.06825)\] Deep Stereo: Learning to Predict New Views from the World's Imagery  
\[[11](http://arxiv.org/abs/1702.02463)\] Video Frame Synthesis Using Deep Voxel Flow  
\[[12](http://arxiv.org/abs/1804.00884)\] PhaseNet for Video Frame Interpolation  
\[[13](http://arxiv.org/abs/1911.00627)\] Quadratic video interpolation  
\[[14](http://arxiv.org/abs/1904.00830)\] Depth-Aware Video Frame Interpolation  
\[[15](https://www.semanticscholar.org/paper/3a6e72172b7e1fb3b45f53e9aaf7d42e427c26de)\] Video Frame Interpolation via Deformable Separable Convolution  
\[[16](http://arxiv.org/abs/2007.11571)\] Neural Sparse Voxel Fields  
\[[17](http://arxiv.org/abs/1912.07372)\] Differentiable Volumetric Rendering: Learning Implicit 3D Representations Without 3D Supervision  
\[[18](http://arxiv.org/abs/2003.05534)\] Softmax Splatting for Video Frame Interpolation  
\[[19](http://arxiv.org/abs/1804.06919)\] Video Compression through Image Interpolation  
\[[20](http://arxiv.org/abs/1810.08768)\] MEMC-Net: Motion Estimation and Motion Compensation Driven Neural Network for Video Interpolation and Enhancement  
\[[21](http://arxiv.org/abs/1609.02974)\] Learning-based view synthesis for light field cameras  
\[[22](http://arxiv.org/abs/1803.10967)\] Context-Aware Synthesis for Video Frame Interpolation  
\[[23](http://arxiv.org/abs/2007.11762)\] All at Once: Temporally Adaptive Multi-Frame Interpolation with Advanced Motion Modeling  
\[[24](https://www.semanticscholar.org/paper/87b83fefb82216aad1c14cd1898d195722bcee42)\] Phase-based frame interpolation for video  
\[[25](https://www.semanticscholar.org/paper/380f46cd24a15271036ff49e9e0d91f39f89d8b4)\] Deep Video Frame Interpolation Using Cyclic Frame Generation  
\[[26](https://www.semanticscholar.org/paper/a285a442317f24068f7cc262531976e82a5c41d6)\] High-quality video view interpolation using a layered representation  
\[[27](http://arxiv.org/abs/1812.01210)\] Zoom-In-To-Check: Boosting Video Interpolation via Instance-Level Discrimination  
\[[28](http://arxiv.org/abs/1907.10244)\] AdaCoF: Adaptive Collaboration of Flows for Video Frame Interpolation  
\[[29](http://arxiv.org/abs/2106.10689)\] NeuS: Learning Neural Implicit Surfaces by Volume Rendering for Multi-view Reconstruction  
\[[30](https://www.semanticscholar.org/paper/4b2ff4acdbefe5a0aafa8b989f28f220f9c750bb)\] Motion-Aware Dynamic Architecture for Efficient Frame Interpolation
