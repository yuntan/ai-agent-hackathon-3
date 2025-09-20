#!/bin/bash

gcloud functions deploy analyze \
  --gen2 \
  --runtime=python311 \
  --region=asia-northeast1 \
  --source=. \
  --entry-point=analyze \
  --trigger-http \
  --memory=512Mi \
  --timeout=540s
