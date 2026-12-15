# Week 1 Notes

## What is a Neural Network (Intuition)?

Intuition: Suppose we have a dataset with 6 houses and we know the size of the house and the price of the house, and you want to fit a function which predicts the price of the house based on the size. 

Based on linear regression, we know we can fit a straigt line, and as the price cannot be negative, so we assign price to zero (where prediction cannot go negative).

You can think of this function which you just fit as a very simple neural network. Also, in NN literature, this function is used quite often and is called ReLU (Rectified Linear Unit).

![single](images/w1-im1.png)

Now, instead of using one single neurons, we can also stack them in layers, and create a network. 

![network](images/w1-im2.png)

## Supervised Learning with Neural Networks

Most of the hype of NN has been due to one form of ML type - supervised learning. 

In supervised learning, you know input(x) and output(y), and you want to learn a function that predicts y given x.

Some examples:
| Input (x) | Output (y) | Application | NN type |
| -- | -- | -- | -- |
Home features | Price | Real Estate | Standard NN (structured data)|
Ad, user info | Click on ad (0/1) | Online adverrising | Standard NN (structured data) |
Image | Object (1,..1000) | Photo Tagging | CNN (unstructured data such as images)
Audio | Text transcript | Speech recognition | RNN (unstructured with temporal component)
English | Chinese | Machine Translation |  RNN (unstructured with temporal component)
Image, Radar info | Position of other cars | Autonomous Driving | Custom/Hybrid NN

Examples of structured vs unstructured data

![example](images/w1-im3.png)

Historically, it was difficult for computers to make sense of unstructured data, but now due to advancement in DL, computers are now much better at understanding unstructured data.

## Why is Deep Learing Taking off now?

The ideas and concepts about DL has been around for decades, so why these models are becoming popular now?

![scale](images/w1-im4.png)

Traditionally, the ML models such as CVM, logistic regression, they tend to increase in performance but after a point they tend to plateau down and be constant in performance if we train more and more data. 

On the other hand, NN models, if they train them with more data and larger NN, they tend to keep improving their performance. 

So the main idea is scale.

![scale](images/w1-im5.png)

(continue Week-2)