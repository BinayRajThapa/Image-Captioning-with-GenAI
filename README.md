# Image Captioning with Generative AI

An AI-powered image captioning application built using **Python, Hugging Face Transformers, BLIP, and Gradio**. The application uses a pretrained BLIP model to analyze uploaded images and automatically generate meaningful natural-language captions.

## 🚀 Project Overview

This project demonstrates how Generative AI and computer vision can be used to understand images and describe their contents in human-readable text.

It uses the **BLIP (Bootstrapping Language-Image Pre-training)** model developed by Salesforce and provides a simple web interface using Gradio.

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **PyTorch** – Deep learning framework.
- **Hugging Face Transformers** – Loading and using pretrained models.
- **BLIP** – Image captioning model.
- **Gradio** – Interactive web interface.
- **Pillow (PIL)** – Image processing.
- **NumPy** – Image array handling.

## ✨ Features

- Upload images through a web interface.
- Automatically analyze image contents using BLIP.
- Generate natural-language image captions.
- Simple and interactive Gradio interface.
- Use a pretrained Hugging Face model without training one from scratch.

## 📸 Application Screenshots

### 1. Gradio Interface

The application starts a local Gradio server and provides an interface where users can upload an image.

![Gradio Interface](screenshots/gradio-interface.png)

### 2. Generated Image Caption

After uploading an image, the BLIP model processes it and generates a descriptive caption.

![Generated Image Caption](screenshots/generated-caption.png)


### 3. Install Dependencies before running

```bash
pip install gradio==5.23.2 transformers==4.38.2 Pillow numpy torch requests==2.31.0 huggingface-hub
```

**Note:** PyTorch installation may depend on your Python version and operating system. This project was developed using a CPU-compatible PyTorch installation.


## 🧠 How It Works

1. The user uploads an image through the Gradio interface.
2. The image is converted into a format suitable for processing.
3. The BLIP processor prepares the image for the pretrained model.
4. The BLIP model analyzes the image and generates caption tokens.
5. The processor decodes the generated tokens into readable text.
6. Gradio displays the generated caption to the user.

## 🤖 Pretrained Model

**Salesforce/blip-image-captioning-base**

[View Model on Hugging Face](https://huggingface.co/Salesforce/blip-image-captioning-base)

## 🎯 Learning Outcomes

Through this project, I gained practical experience with:

- Working with pretrained Generative AI models.
- Understanding Hugging Face Transformers.
- Implementing image captioning using BLIP.
- Integrating deep learning models with Gradio.
- Building interactive AI applications using Python.
- Creating virtual environments and managing dependencies.

## 📚 Course

**IBM AI Developer Professional Certificate**

Course: Building Generative AI-Powered Applications with Python

Module: Image Captioning with Generative AI

---

**Developed as part of my journey into Artificial Intelligence and Generative AI.**