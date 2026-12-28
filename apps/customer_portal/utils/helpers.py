import torch
import torch.nn as nn
from torchvision import models
from apps.customer_portal.constants import BACK_EYE_CLASS_LABELS, FRONT_EYE_CLASS_LABELS

import torch
import torch.nn as nn
from torchvision import models

# Define your class labels

def get_model(eye_type):
    # Load base VGG19 model
    model = models.vgg19(pretrained=False)

    # Freeze all convolutional layers
    for param in model.features.parameters():
        param.requires_grad = False

    # Rebuild the classifier head used during training
    model.classifier = nn.Sequential(
        nn.Linear(25088, 512),
        nn.ReLU(),
        nn.BatchNorm1d(512),
        nn.Dropout(0.3),
        nn.Linear(512, 5 if eye_type == 'Anterior' else 4)
    )

    # Load appropriate weights
    weight_path = 'static/fronteye.pth' if eye_type == 'Anterior' else 'static/backeye.pth'
    model.load_state_dict(torch.load(weight_path, map_location=torch.device('cpu')), strict=False)

    class_labels = FRONT_EYE_CLASS_LABELS if eye_type == 'Anterior' else BACK_EYE_CLASS_LABELS
    return model.eval(), class_labels
