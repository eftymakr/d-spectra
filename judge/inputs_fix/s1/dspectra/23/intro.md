## Related Works

Radar and camera sensor fusion has been extensively studied for autonomous driving, with a focus on improving object detection, distance estimation, and calibration accuracy. Early approaches often relied on late fusion strategies, where outputs from individual sensors were combined at the result level \[[13](http://arxiv.org/abs/2209.06535)\]. However, these methods limited the ability to fully exploit the complementary properties of radar and camera data \[[13](http://arxiv.org/abs/2209.06535)\]. More recent works have explored early fusion strategies, where features from both modalities are combined at the feature level to enhance performance \[[13](http://arxiv.org/abs/2209.06535)\].

Several studies have focused on the challenges of radar data, particularly due to its sparsity and measurement uncertainty. For instance, \[[10](http://arxiv.org/abs/2007.14366)\] highlights the limitations of using radar for perception due to noise and ambiguities, and proposes a voxel-based early fusion and attention-based late fusion approach to better exploit geometric and dynamic information. This work demonstrates that combining radar with LiDAR can improve object detection and velocity estimation in real-world scenarios \[[10](http://arxiv.org/abs/2007.14366)\].

The importance of extrinsic calibration in sensor fusion has also been widely discussed. \[[12](https://www.semanticscholar.org/paper/0955326c67a947b5fac5fbae7238d04fc9adc251)\] addresses the calibration of radar-LiDAR-camera systems, emphasizing the challenges posed by the sparse informativeness of radar measurements. They propose a novel calibration method involving a special target design and a two-step optimization procedure to improve the accuracy of extrinsic parameters \[[12](https://www.semanticscholar.org/paper/0955326c67a947b5fac5fbae7238d04fc9adc251)\]. Similarly, \[[17](http://arxiv.org/abs/2103.07505)\] presents a continuous-time 3D radar-to-camera extrinsic calibration algorithm that utilizes radar velocity measurements without requiring specialized retroreflectors, making it more practical for real-world deployment \[[17](http://arxiv.org/abs/2103.07505)\].

In the context of radar-camera fusion, \[[1](http://arxiv.org/abs/2009.08428)\] introduces a middle-fusion approach that combines radar point clouds with RGB images for object detection and distance estimation. This method uses a Radar Proposal Refinement (RPR) network to generate accurate object proposals and distance estimations by leveraging both radar and image information \[[1](http://arxiv.org/abs/2009.08428)\]. \[[2](http://arxiv.org/abs/2011.04841)\] further advances this idea with CenterFusion, which uses a center point detection network and a frustum-based method to associate radar detections with object center points, improving velocity estimation accuracy without additional temporal information \[[2](http://arxiv.org/abs/2011.04841)\].

Recent works have also explored the use of transformer-based architectures for radar-camera fusion. \[[13](http://arxiv.org/abs/2209.06535)\] proposes a spatio-contextual fusion transformer that effectively exploits both spatial and contextual properties of camera and radar data for 3D object detection. This approach achieves state-of-the-art performance on the nuScenes dataset, demonstrating the potential of transformer-based methods in this domain \[[13](http://arxiv.org/abs/2209.06535)\].

In addition, \[[21](http://arxiv.org/abs/2307.10249)\] introduces RCM-Fusion, a radar-camera multi-level fusion approach that combines features and instances at different levels to improve 3D object detection performance. This method leverages radar-guided BEV encoding and radar grid point refinement to reduce localization errors and enhance detection accuracy \[[21](http://arxiv.org/abs/2307.10249)\].

Finally, \[[22](http://arxiv.org/abs/2302.10511)\] presents MVFusion, a novel multi-view radar-camera fusion method that emphasizes semantic alignment and cross-modal information interaction. By injecting semantic alignment into radar features and using a radar-guided fusion transformer, MVFusion achieves state-of-the-art performance on the nuScenes dataset \[[22](http://arxiv.org/abs/2302.10511)\].

### References

1. Radar-Camera Sensor Fusion for Joint Object Detection and Distance Estimation in Autonomous Vehicles [http://arxiv.org/abs/2009.08428]  
2. CenterFusion: Center-based Radar and Camera Fusion for 3D Object Detection [http://arxiv.org/abs/2011.04841]  
3. Lift, Splat, Shoot: Encoding Images From Arbitrary Camera Rigs by Implicitly Unprojecting to 3D [http://arxiv.org/abs/2008.05711]  
4. Multi-view 3D Object Detection Network for Autonomous Driving [http://arxiv.org/abs/1611.07759]  
5. Improved Orientation Estimation and Detection with Hybrid Object Detection Networks for Automotive Radar [http://arxiv.org/abs/2205.02111]  
6. Rich Feature Hierarchies for Accurate Object Detection and Semantic Segmentation [http://arxiv.org/abs/1311.2524]  
7. RODNet: A Real-Time Radar Object Detection Network Cross-Supervised by Camera-Radar Fused Object 3D Localization [http://arxiv.org/abs/2102.05150]  
8. RCFusion: Fusing 4-D Radar and Camera With Bird’s-Eye View Features for 3-D Object Detection [https://www.semanticscholar.org/paper/31cddde4f300fe043e0de0d0373affedd0539685]  
9. CramNet: Camera-Radar Fusion with Ray-Constrained Cross-Attention for Robust 3D Object Detection [http://arxiv.org/abs/2210.09267]  
10. RadarNet: Exploiting Radar for Robust Perception of Dynamic Objects [http://arxiv.org/abs/2007.14366]  
11. Radar-Camera Fusion for Object Detection and Semantic Segmentation in Autonomous Driving: A Comprehensive Review [http://arxiv.org/abs/2304.10410]  
12. Extrinsic 6DoF calibration of a radar-LiDAR-camera system enhanced by radar cross section estimates evaluation [https://www.semanticscholar.org/paper/0955326c67a947b5fac5fbae7238d04fc9adc251]  
13. CRAFT: Camera-Radar 3D Object Detection with Spatio-Contextual Fusion Transformer [http://arxiv.org/abs/2209.06535]  
14. Towards Deep Radar Perception for Autonomous Driving: Datasets, Methods, and Challenges [https://www.semanticscholar.org/paper/2726fb04936e6c668dff18b2117e92e34c826698]  
15. A Comparative Study on Camera-Radar Calibration Methods [https://www.semanticscholar.org/paper/fa7f4199640500d48c0671181ea6a8dce3141123]  
16. CRN: Camera Radar Net for Accurate, Robust, Efficient 3D Perception [http://arxiv.org/abs/2304.00670]  
17. A Continuous-Time Approach for 3D Radar-to-Camera Extrinsic Calibration [http://arxiv.org/abs/2103.07505]  
18. CARRADA Dataset: Camera and Automotive Radar with Range- Angle- Doppler Annotations [http://arxiv.org/abs/2005.01456]  
19. Automatic Targetless Extrinsic Calibration of Multiple 3D LiDARs and Radars [https://www.semanticscholar.org/paper/0e88fc24ae7694d0b1a2fe78322936fc568bc7d2]  
20. An Extrinsic Calibration Tool for Radar, Camera and Lidar [https://www.semanticscholar.org/paper/4d4dbbcf27d991aeab43dafb82a105bb5512b799]  
21. RCM-Fusion: Radar-Camera Multi-Level Fusion for 3D Object Detection [http://arxiv.org/abs/2307.10249]  
22. MVFusion: Multi-View 3D Object Detection with Semantic-aligned Radar and Camera Fusion [http://arxiv.org/abs/2302.10511]
