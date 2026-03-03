# Demo: Domain 4 — Implement Computer Vision Solutions

## What This Demo Covers

- Azure Vision in Foundry Tools: caption, tags, object detection, OCR
- Custom Vision: classification vs. object detection decision guide
- Precision vs. Recall interpretation (exam favourite)
- Video Indexer and Spatial Analysis comparison

## Running Without Azure (Simulation Mode)

```bash
python demo_vision.py
```

The demo shows realistic simulated outputs including bounding boxes, confidence scores, OCR text, and model evaluation metrics.

## Running With Azure (Real Mode)

```bash
pip install azure-ai-vision-imageanalysis azure-identity

export VISION_ENDPOINT="https://your-vision.cognitiveservices.azure.com"
python demo_vision.py
```

## Critical Exam Decisions

### "Which Azure Vision feature?"

| Need | Feature |
|------|---------|
| Describe entire image | Caption |
| Get content labels | Tags |
| Find object LOCATIONS | Objects (+ bounding boxes) |
| Extract text from image | OCR / Read API |
| Detect people's locations | People feature |
| Identify who someone IS | Azure AI Face (separate — requires approval) |

### "Custom Vision: Classification or Detection?"

- **"What type is this?"** → Classification → outputs a label
- **"Where are the objects?"** → Object Detection → outputs bounding boxes

### Precision vs. Recall Quick Reference

```
Precision = "When I predict positive, am I right?"
  High precision → few false alarms
  Low precision  → too many false alarms

Recall = "Do I find all the actual positives?"
  High recall    → finds most real defects
  Low recall     → misses many defects
```

**Exam scenario**: "Model generates too many false defect alerts"
→ Low precision → Raise confidence threshold or add diverse negative examples

**Exam scenario**: "Model misses many real defects"
→ Low recall → Add more training images of missed defect types
