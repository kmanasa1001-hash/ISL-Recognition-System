# Indian Sign Language datasets and research resources

Always inspect the dataset's current licence, access conditions, consent provisions and
redistribution terms before downloading, training, publishing or deploying a model.

## Recommended starting datasets

1. **INCLUDE (isolated ISL recognition)**
   - Dataset card: https://huggingface.co/datasets/ai4bharat/INCLUDE
   - Training code: https://github.com/AI4Bharat/INCLUDE
   - The project provides an isolated-sign recognition workflow and code for extracting
     MediaPipe/pose keypoints and training models. Its data reflects particular collection
     conditions and regional variation; do not assume it represents all ISL users.
   - Paper: https://doi.org/10.1145/3394171.3413528

2. **ISL-500**
   - Dataset card: https://huggingface.co/datasets/ISL500/ISL-DATA
   - Describes 500 signs from 15 signers, with videos and extracted landmarks.
   - Dataset card indicates academic/research use; confirm exact terms on the host before use.

3. **iSign (continuous ISL processing and translation benchmark)**
   - Project website: https://exploration-lab.github.io/iSign/
   - Hugging Face dataset: https://huggingface.co/datasets/Exploration-Lab/iSign
   - Paper: https://aclanthology.org/2024.findings-acl.643/
   - Includes tasks such as sign-video-to-text, pose-to-text, text-to-pose, word prediction
     and semantic similarity. The dataset card states CC-BY-NC-SA 4.0, so it is not suitable
     for commercial use without separate permission. It is much larger than a beginner
     download; check storage and download requirements first.

4. **FDMSE-ISL / ARGISL**
   - Project and dictionary: https://cs.rkmvu.ac.in/~isl/index.html
   - Describes a large ISL vocabulary and research dataset access by request. Contact the
     project for access and conditions.

## Suggested approach
- Start with INCLUDE or ISL-500 for isolated sign recognition.
- Use iSign only when you are ready to research continuous sentence translation.
- The starter training script in this project expects a custom class-folder video layout.
  Dataset-specific conversion is required before using the public datasets.
- For text-to-sign, use expert-approved sign video references or a validated avatar/pose
  sequence corpus. This project deliberately does not fabricate sign videos from English
  text. Its current phrase library is a placeholder until licensed reference media is added.

## Evaluation and ethics
- Split by signer, not random clips, to measure generalization to unseen people.
- Report macro-F1, per-class precision/recall, confusion matrix and signer-independent accuracy.
- Obtain informed consent for any locally recorded clips.
- Work with Deaf native ISL signers and qualified ISL educators for annotation and evaluation.
- Protect faces and video data; use role-based access, retention limits and secure transport.
- Treat model confidence as a model score, not certainty or proof of meaning.
