# Domain 4: Implement Computer Vision Solutions
## Weight: 10–15%

---

## Overview

Covers analyzing images and videos using Azure Vision in Foundry Tools, training custom vision models, Video Indexer, and Spatial Analysis. Know when to use prebuilt vs. custom models and which service handles which scenario.

---

## 4.1 Image Analysis with Azure Vision in Foundry Tools

### Available Analysis Features

| Feature | What It Does | API Call |
|---------|-------------|---------|
| Caption | One-sentence description of image | `VisualFeatures.CAPTION` |
| Dense captions | Multiple detailed captions for image regions | `VisualFeatures.DENSE_CAPTIONS` |
| Tags | List of content labels with confidence | `VisualFeatures.TAGS` |
| Objects | Detect and locate objects with bounding boxes | `VisualFeatures.OBJECTS` |
| Smart crop | Find best crop region for given aspect ratio | `VisualFeatures.SMART_CROPS` |
| People | Detect people (location only, no identity) | `VisualFeatures.PEOPLE` |
| OCR | Extract text from images (printed + handwritten) | Read API (separate endpoint) |

**Exam gotcha**: Face recognition (identity matching) is a SEPARATE service (Azure AI Face) that requires additional access approval. Azure Vision's People feature only detects location, not identity.

### Image Analysis (Python SDK)

```python
from azure.ai.vision.imageanalysis import ImageAnalysisClient
from azure.ai.vision.imageanalysis.models import VisualFeatures
from azure.identity import DefaultAzureCredential

client = ImageAnalysisClient(
    endpoint=os.environ["VISION_ENDPOINT"],
    credential=DefaultAzureCredential()
)

result = client.analyze_from_url(
    image_url="https://example.com/sample.jpg",
    visual_features=[
        VisualFeatures.CAPTION,
        VisualFeatures.OBJECTS,
        VisualFeatures.TAGS,
        VisualFeatures.READ   # OCR
    ],
    language="en"
)

# Access results
print(f"Caption: {result.caption.text} ({result.caption.confidence:.2f})")
for tag in result.tags.list:
    print(f"Tag: {tag.name} ({tag.confidence:.2f})")
for obj in result.objects.list:
    print(f"Object: {obj.tags[0].name} at {obj.bounding_box}")
```

### OCR with Azure Vision

```python
# OCR is accessed via the Read API
result = client.analyze_from_url(
    image_url="https://example.com/document.jpg",
    visual_features=[VisualFeatures.READ]
)

for line in result.read.blocks[0].lines:
    print(f"Text: {line.text}")
```

**Key facts**:
- Azure Vision OCR handles **both printed and handwritten** text in the same call
- Supports 50+ languages
- Returns bounding box coordinates for each word and line
- **Exam rule**: "Extract text from image/photo/handwritten note" = Azure Vision OCR (Read API)

---

## 4.2 Custom Vision Models

### Classification vs. Object Detection

| Aspect | Image Classification | Object Detection |
|--------|---------------------|-----------------|
| Question answered | "What type is this?" | "Where are objects in this image?" |
| Output | Label + confidence | Bounding box + label + confidence |
| Training images needed | ~50 per class | ~50 per class per object |
| Use case | Product type, document category | Defect location, inventory counting |
| Exam scenario | "Classify factory part type" | "Detect and locate defects" |

### Custom Vision Workflow

```
1. Create project (classification or detection)
       ↓
2. Upload and label training images
       ↓
3. Train the model (Quick Training or Advanced)
       ↓
4. Evaluate with test images
       ↓
5. Publish the iteration (creates a prediction endpoint)
       ↓
6. Consume via prediction endpoint URL
```

### Key Evaluation Metrics

| Metric | Meaning | Target |
|--------|---------|--------|
| Precision | Of all "positive" predictions, % correct | High (avoid false positives) |
| Recall | Of all actual positives, % detected | High (avoid false negatives) |
| AP (Avg Precision) | Area under precision-recall curve | Closer to 1.0 = better |
| mAP | Mean AP across all classes (detection) | Closer to 1.0 = better |

**Exam tip**: Low precision = too many false positives. Low recall = missing detections.

### Custom Vision — Code First

For production deployments, use the **Custom Vision Training SDK** to:
- Upload images programmatically
- Train iterations via API
- Publish trained iterations
- Query prediction endpoint

```python
from azure.cognitiveservices.vision.customvision.training import CustomVisionTrainingClient
from azure.cognitiveservices.vision.customvision.prediction import CustomVisionPredictionClient
from msrest.authentication import ApiKeyCredentials

# Training client
training_credentials = ApiKeyCredentials(in_headers={"Training-key": TRAINING_KEY})
trainer = CustomVisionTrainingClient(ENDPOINT, training_credentials)

# Create project
project = trainer.create_project("DefectDetector", domain_id=OBJECT_DETECTION_DOMAIN)

# Create tags
defect_tag = trainer.create_tag(project.id, "Defect")
ok_tag = trainer.create_tag(project.id, "OK")

# Upload images with tags
with open("defect_image.jpg", "rb") as img:
    trainer.create_images_from_data(
        project.id,
        img.read(),
        tag_ids=[defect_tag.id]
    )

# Train
iteration = trainer.train_project(project.id)
# Wait for training...

# Publish iteration
trainer.publish_iteration(project.id, iteration.id, "Production", PREDICTION_RESOURCE_ID)
```

---

## 4.3 Video Analysis

### Azure AI Video Indexer

**Purpose**: Extract rich insights from video and audio content.

**Insights extracted**:

| Category | Specific Insights |
|----------|------------------|
| Speech | Transcript, keywords, topics |
| Vision | Scene segmentation, labels, objects |
| People | Face detection (if approved), speaker identification |
| Text | On-screen text (OCR from video frames) |
| Emotions | Detected emotions per segment |
| Brands | Brand/logo mentions |

**Key facts**:
- Accessed via Video Indexer portal or REST API
- Outputs JSON with timestamps for each insight
- Supports live stream analysis (near real-time)
- **Exam rule**: "Extract topics and transcript from recorded meeting video" = **Video Indexer**

### Spatial Analysis (Azure Vision in Foundry Tools)

**Purpose**: Analyze people's **presence and movement** in video feeds (not identification).

**Capabilities**:
- Count people in a zone
- Detect when people enter/exit a zone
- Measure crowd density
- Detect distance between people
- Track movement patterns

**Architecture**:
```
IP Camera → Azure Stack Edge (or local container) → Spatial Analysis container → Events
```

**Key facts**:
- Runs as a **container** (on edge devices or in Azure)
- Processes video locally — only events/metadata sent to cloud
- Uses Azure IoT Hub to emit events
- **Does NOT identify individuals** — only detects presence/location
- **Exam rule**: "Detect how many people enter a store / count crowd in retail" = **Spatial Analysis**

### Video Indexer vs. Spatial Analysis

| Factor | Video Indexer | Spatial Analysis |
|--------|--------------|-----------------|
| Input | Recorded or live video | Live camera stream |
| Output | Rich insights (transcript, topics, faces) | People presence/movement events |
| Processing | Cloud-based | Edge container |
| Use case | Media analysis, content discovery | Retail analytics, safety monitoring |
| Identification | Yes (faces, with approval) | No (anonymous) |

---

## Practice Questions — Domain 4

**Q1**: A retail company wants to count the number of customers entering their stores each hour and track their movement patterns. They want to process video locally due to data privacy regulations. Which service should you use?

A) Azure AI Video Indexer
B) Azure AI Face API
C) Azure Vision Spatial Analysis in a container
D) Azure AI Custom Vision with object detection

**Answer: C** — Spatial Analysis runs as a container (on-premise/edge), counts people, tracks movement, and does not identify individuals. Video Indexer (A) is cloud-based and more for content insights. Face API (B) identifies individuals. Custom Vision (D) requires training and doesn't do real-time tracking.

---

**Q2**: Your quality control team needs to detect the location of defects in product images on a conveyor belt. The defects vary in position across the image. What type of Custom Vision model should you build?

A) Image classification — multi-label
B) Image classification — multi-class
C) Object detection
D) Azure Vision image analysis with OBJECTS feature

**Answer: C** — Object detection finds AND locates objects (with bounding boxes). Classification only labels the whole image, not object positions. Azure Vision (D) uses prebuilt models that can't be trained on custom defect types.

---

## Related Documentation

- [Azure AI Vision documentation](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/)
- [Azure AI Custom Vision](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/)
- [Azure AI Video Indexer](https://learn.microsoft.com/en-us/azure/azure-video-indexer/)
- [Spatial Analysis](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/intro-to-spatial-analysis-public-preview)
