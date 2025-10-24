# CNN Model Summary: Traffic Sign Classification

By  Kareem Ahmed

This document summarizes the architecture and performance of a simple convolutional neural network used for classifying Traffic signs. It is part of a project for CS50AI: HarvardX intro to Artificial Intelligence with Python Course.

***

## Performance Metrics

This table summarizes the final accuracy and loss for both the training and testing datasets.
Note:

- V0.4 received 20 Epochs of training, and a dropout rate.
- V0.5 Was not saved to a file.
- V0.5/V0.6 Introduced same padding convolution.

| Model Version | Training Accuracy | Training Loss | Testing Accuracy | Testing Loss |
| :--- | :--- | :--- | :--- | :--- |
| 0.0 | 0.9361 | 0.2403 | 0.9329 | 0.2587 |
| 0.1 | 0.9344 | 0.2537 | 0.9290 | 0.2872 |
| 0.2 | 0.5200 | 1.5034 |  0.5275 | 1.4251  |
| 0.3 | 0.9259 | 0.2453  |  0.9094 | 0.3516  |
| 0.4 | 0.9603 | 0.1578  |  0.9816 | 0.0834  |
| 0.4 | 0.9663 | 0.1249  |  0.9755 | 0.0993  |
| **0.6** | 0.9825 | 0.0744  |  **0.9911** | **0.0315**  |

***

## Models Architecture

This table breaks down the structure and parameters of the model.
Some Constants:

- Activation: ReLU
- Convolution Kernel: 3x3
- MaxPool Parameter: 2x2, Except for V0.2 which had 3x3
- Dropout rate: 0.4

| Model Version | Filename                         | Num of Conv Layers | Num of MaxPool Layers | Conv Layer      | Structure                | Training EPOCHS |
| :------------ | :------------------------------- | :----------------- | :-------------------- | :-------------- | :----------------------- | :-------------- |
| 0.0           | V0.0_2CN-64-3-relu-_2MP-2-       | 2                  | 2                     | 64              | 2(C->MP)                 | 10              |
| 0.1           | V0.1_2CN-64-3-relu-_1MP-3-.keras | 2                  | 1                     | 64              | 2C->MP->GP               | 10              |
| 0.2           | V0.2_2CN-32-3-relu-_2MP-2-.keras | 2                  | 1                     | 32              | 2C->MP->GP               | 10              |
| 0.3           | V0.3_3CN-32-3-relu-_2MP-2-.keras | 3                  | 2                     | 32-32-32        | 2(C->MP)->C->GP          | 10              |
| 0.4           | V0.4_3CN_2MP_GP_D.keras          | 3                  | 2                     | 32-64-128       | 2(C->MP)->C->GP->D(0.4)  | 20              |
| 0.5           | V0.5_5CN_2MP_GP_D.keras          | 5                  | 2                     | 2(32)-2(64)-128 | 2(2C->MP)->C->GP->D(0.4) | 10              |
| 0.6           | V0.6_5CN_2MP_GP_D.keras          | 5                  | 2                     | 2(32)-2(64)-128 | 2(2C->MP)->C->GP->D(0.4) | 20              |

***

## Training Data

Total 26640 spread across 43 categories

Data provided by [J. Stallkamp, M. Schlipsing, J. Salmen, and C. Igel. The German Traffic Sign Recognition Benchmark: A multi-class classification competition. In Proceedings of the IEEE International Joint Conference on Neural Networks, pages 1453–1460. 2011](http://benchmark.ini.rub.de/index.php?section=gtsrb&subsection=dataset#Acknowledgements)
